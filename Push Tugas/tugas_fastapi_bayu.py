from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional

# Inisialisasi aplikasi FastAPI
app = FastAPI(
    title="Task Management API",
    description="Backend service dasar berbasis HTTP REST API untuk mengelola daftar tugas",
    version="1.0.0"
)


# 1. VALIDASI SKEMA DATA (Pydantic BaseModel)



class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, description="Judul tugas wajib diisi")
    description: Optional[str] = Field(default="", description="Deskripsi tambahan tugas")
    completed: bool = Field(default=False, description="Status penyelesaian tugas")


class TaskUpdate(BaseModel):
    title: str = Field(..., min_length=1, description="Judul tugas baru")
    description: Optional[str] = Field(default="", description="Deskripsi tugas baru")
    completed: bool = Field(..., description="Status penyelesaian tugas (True/False)")


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = ""
    completed: bool

tasks_db = [
    {"id": 1, "title": "Belajar FastAPI", "description": "Membuat endpoint CRUD dasar", "completed": False}
]
current_id = 1



@app.get("/tasks", response_model=list[TaskResponse], status_code=status.HTTP_200_OK)
def get_all_tasks():
    return tasks_db



@app.get("/tasks/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def get_task_by_id(task_id: int):
    if task_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID tugas harus berupa angka positif."
        )
    for task in tasks_db:
        if task["id"] == task_id:
            return task
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Tugas dengan ID {task_id} tidak ditemukan."
    )



@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate):
    global current_id

   
    if not task_data.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Judul tugas tidak boleh hanya berisi spasi."
        )

    current_id += 1
    new_task = {
        "id": current_id,
        "title": task_data.title.strip(),
        "description": task_data.description,
        "completed": task_data.completed
    }
    tasks_db.append(new_task)
    return new_task



@app.put("/tasks/{task_id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def update_task(task_id: int, task_data: TaskUpdate):
    if task_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID tugas harus berupa angka positif."
        )

    if not task_data.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Judul tugas tidak boleh kosong atau hanya spasi."
        )

    for task in tasks_db:
        if task["id"] == task_id:
            task["title"] = task_data.title.strip()
            task["description"] = task_data.description
            task["completed"] = task_data.completed
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Tugas dengan ID {task_id} tidak ditemukan."
    )



@app.delete("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def delete_task(task_id: int):
    if task_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID tugas harus berupa angka positif."
        )

    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            deleted_task = tasks_db.pop(index)
            return {
                "message": "Tugas berhasil dihapus.",
                "deleted_task": deleted_task
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Tugas dengan ID {task_id} tidak ditemukan."
    )