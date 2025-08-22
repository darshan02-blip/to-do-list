from datetime import datetime
from storage import load_tasks, save_tasks

tasks = load_tasks()

def add_task(title, due_date=None, priority="Medium"):
    task = {
        "title": title,
        "done": False,
        "due_date": due_date,
        "priority": priority
    }
    tasks.append(task)
    save_tasks(tasks)

def update_task(index, title=None, due_date=None, priority=None):
    if 0 <= index < len(tasks):
        if title: tasks[index]["title"] = title
        if due_date: tasks[index]["due_date"] = due_date
        if priority: tasks[index]["priority"] = priority
        save_tasks(tasks)

def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)

def mark_done(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = True
        save_tasks(tasks)

def get_stats():
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    pending = total - done
    return {"total": total, "done": done, "pending": pending}

def get_all_tasks():
    return tasks
