from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Task Management API",
    description="Backend service dasar berbasis HTTP REST API untuk mengelola daftar tugas.",
    version="1.0.0",
)


# 1. Cetakan validasi data menggunakan Pydantic
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: str | None = None
    is_completed: bool = False


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = None
    is_completed: bool | None = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None = None
    is_completed: bool


# 2. Penyimpanan data sementara (list berisi dictionary)
tasks_db: list[dict] = [
    {
        "id": 1,
        "title": "Belajar Dasar HTTP",
        "description": "Mempelajari GET, POST, PUT, DELETE",
        "is_completed": False,
    },
    {
        "id": 2,
        "title": "Membuat FastAPI pertama",
        "description": "Praktik Mempelajari FastAPI",
        "is_completed": False,
    },
]
next_id = 3


# 3. Endpoint GET: Mengambil seluruh daftar tugas
@app.get("/tasks", response_model=list[TaskResponse], status_code=status.HTTP_200_OK)
def get_all_tasks():
    return tasks_db


# 4. Endpoint GET: Mengambil tugas berdasarkan ID
@app.get("/tasks/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def get_task_by_id(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Tugas dengan ID {task_id} tidak ditemukan.",
    )


# 5. Endpoint POST: Membuat tugas baru
@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_in: TaskCreate):
    global next_id

    clean_title = task_in.title.strip()
    if not clean_title:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Judul tugas tidak boleh hanya berisi spasi kosong.",
        )

    # Cek duplikasi judul tugas menggunakan perulangan
    for task in tasks_db:
        if task["title"].lower() == clean_title.lower():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Tugas dengan judul '{clean_title}' sudah ada.",
            )

    new_task = {
        "id": next_id,
        "title": clean_title,
        "description": task_in.description,
        "is_completed": task_in.is_completed,
    }
    tasks_db.append(new_task)
    next_id += 1
    return new_task


# 6. Endpoint PUT: Memperbarui isi atau status tugas berdasarkan ID
@app.put("/tasks/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def update_task(task_id: int, task_in: TaskUpdate):
    for task in tasks_db:
        if task["id"] == task_id:
            if task_in.title is not None:
                clean_title = task_in.title.strip()
                if not clean_title:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Judul tugas tidak boleh kosong.",
                    )
                task["title"] = clean_title

            if task_in.description is not None:
                task["description"] = task_in.description

            if task_in.is_completed is not None:
                task["is_completed"] = task_in.is_completed

            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Tugas dengan ID {task_id} tidak ditemukan.",
    )


# 7. Endpoint DELETE: Menghapus tugas berdasarkan ID
@app.delete("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def delete_task(task_id: int):
    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            deleted_task = tasks_db.pop(index)
            return {
                "message": f"Tugas '{deleted_task['title']}' berhasil dihapus.",
                "deleted_task": deleted_task,
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Tugas dengan ID {task_id} tidak ditemukan.",
    )