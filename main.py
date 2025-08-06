from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Our in-memory "database"
tasks = []

class Task(BaseModel):
    id: int
    title: str


@app.get("/")
def read_root():
    return {"message": "Welcome to the To-DO list API!"}

@app.get("/tasks")
def read_tasks():
    return {"tasks": tasks}

@app.post("/tasks/")
def create_task(task: Task):
    tasks.append(task)
    return {"message": "Task created successfully", "task": task}
@app.get("/tasks/{task_id}")
def read_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return {"task": task}
    return {"message": "Task not found"}

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    for index, existing_task in enumerate(tasks):
        if existing_task.id == task_id:
            tasks[index] = task
            return {"message": "Task updated successfully", "task": task}
    return {"message": "Task not found"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks
    tasks = [task for task in tasks if task.id != task_id]
    return {"message": "Task deleted successfully"}

