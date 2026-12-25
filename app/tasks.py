
from fastapi import APIRouter, HTTPException
from app.models import Task

# Create a router
router = APIRouter()

# Temporary storage for tasks
tasks = []

# Generate task IDs
next_id = 1


# 1. CREATE TASK
@router.post("/tasks")
def create_task(task: Task):

    global next_id

    new_task = {
        "id": next_id,
        "title": task.title,
        "completed": task.completed
    }

    tasks.append(new_task)

    next_id += 1

    return new_task


# 2. GET ALL TASKS
@router.get("/tasks")
def get_tasks():

    return tasks


# 3. GET TASK BY ID
@router.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:

        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# 4. DELETE TASK
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    for task in tasks:

        if task["id"] == task_id:

            tasks.remove(task)

            return {
                "message": "Task deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
