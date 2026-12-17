"""Aplikasi Streamlit untuk menemukan perangkat pada jaringan lokal."""

from __future__ import annotations

import ipaddress
import platform
import re
import socket
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from typing import Iterable

import streamlit as st


@dataclass(frozen=True)
class Device:
    """Informasi perangkat yang merespons pemeriksaan jaringan."""

    ip: str
    hostname: str
    mac: str
    status: str


def get_local_ip() -> str:
    """Ambil alamat IP lokal yang dipilih sistem untuk koneksi jaringan."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("8.8.8.8", 80))
        return sock.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        sock.close()


def default_network() -> str:
    """Tentukan jaringan /24 yang umum digunakan dari IP lokal."""
    local_ip = get_local_ip()
    if local_ip == "127.0.0.1":
        return "127.0.0.0/24"
    address = ipaddress.IPv4Address(local_ip)
    network = ipaddress.IPv4Network(f"{address}/24", strict=False)
    return str(network)


def ping(ip: str, timeout_ms: int) -> bool:
    """Periksa apakah satu alamat merespons ICMP echo."""
    if platform.system().lower() == "windows":
        command = ["ping", "-n", "1", "-w", str(timeout_ms), ip]
    else:
        timeout_seconds = max(1, round(timeout_ms / 1000))
        command = ["ping", "-c", "1", "-W", str(timeout_seconds), ip]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            check=False,
            timeout=max(2, timeout_ms / 1000 + 1),
            text=True,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return result.returncode == 0


def hostname_for(ip: str) -> str:
    """Cari hostname dari reverse DNS; kembalikan tanda jika tidak tersedia."""
    try:
        return socket.gethostbyaddr(ip)[0]
    except (socket.herror, socket.gaierror, OSError):
        return "-"


def mac_addresses() -> dict[str, str]:
    """Baca tabel ARP lokal untuk memetakan IP ke alamat MAC."""
    try:
        output = subprocess.run(
            ["arp", "-a"], capture_output=True, check=False, text=True, timeout=5
        ).stdout
    except (OSError, subprocess.TimeoutExpired):
        return {}

    result: dict[str, str] = {}
    pattern = re.compile(
        r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+(?P<mac>[0-9a-fA-F:-]{11,17})"
    )
    for match in pattern.finditer(output):
        result[match.group("ip")] = match.group("mac").replace("-", ":").upper()
    return result


def scan_network(network: ipaddress.IPv4Network, timeout_ms: int) -> list[Device]:
    """Ping semua host pada jaringan secara paralel dan kumpulkan hasilnya."""
    addresses: Iterable[str] = (str(address) for address in network.hosts())
    found_ips: list[str] = []

    with ThreadPoolExecutor(max_workers=64) as executor:
        jobs = {executor.submit(ping, ip, timeout_ms): ip for ip in addresses}
        for job in as_completed(jobs):
            if job.result():
                found_ips.append(jobs[job])

    macs = mac_addresses()
    return [
        Device(
            ip=ip,
            hostname=hostname_for(ip),
            mac=macs.get(ip, "Tidak tersedia"),
            status="Aktif",
        )
        for ip in sorted(found_ips, key=ipaddress.IPv4Address)
    ]


st.set_page_config(page_title="Cek Perangkat Jaringan", page_icon="📡", layout="wide")
st.title("📡 Cek Perangkat di Jaringan Lokal")
st.caption("Gunakan hanya pada jaringan yang Anda miliki atau punya izin untuk periksa.")

with st.sidebar:
    st.header("Pengaturan pemindaian")
    suggested_network = default_network()
    network_text = st.text_input("Jaringan (CIDR)", value=suggested_network)
    timeout_ms = st.slider("Timeout tiap perangkat (ms)", 100, 2000, 500, 100)
    st.info("Contoh: 192.168.1.0/24. Perangkat yang memblokir ICMP mungkin tidak muncul.")

if "devices" not in st.session_state:
    st.session_state.devices = []

try:
    network = ipaddress.ip_network(network_text.strip(), strict=False)
    if not isinstance(network, ipaddress.IPv4Network):
        raise ValueError("Gunakan jaringan IPv4.")
    if network.num_addresses > 4096:
        raise ValueError("Jaringan terlalu besar. Gunakan maksimal /20.")
except ValueError as error:
    st.error(f"CIDR tidak valid: {error}")
    st.stop()

if st.button("🔎 Mulai pemindaian", type="primary"):
    with st.spinner(f"Memeriksa {max(0, network.num_addresses - 2):,} alamat..."):
        st.session_state.devices = scan_network(network, timeout_ms)

devices = st.session_state.devices
col1, col2, col3 = st.columns(3)
col1.metric("Jaringan", str(network))
col2.metric("Perangkat aktif", len(devices))
col3.metric("IP lokal", get_local_ip())

if devices:
    st.dataframe(
        [asdict(device) for device in devices],
        column_config={
            "ip": "IP Address",
            "hostname": "Hostname",
            "mac": "MAC Address",
            "status": "Status",
        },
        hide_index=True,
        use_container_width=True,
    )
    csv_data = "ip,hostname,mac,status\n" + "\n".join(
        f"{device.ip},{device.hostname},{device.mac},{device.status}"
        for device in devices
    )
    st.download_button(
        "⬇️ Unduh hasil CSV",
        data=csv_data,
        file_name="hasil-pemindaian-jaringan.csv",
        mime="text/csv",
    )
else:
    st.info("Belum ada hasil. Klik tombol pemindaian untuk mulai.")
