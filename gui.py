import tkinter as tk
from task_manager import add_task, delete_task, mark_done, get_all_tasks, get_stats

def gui_mode():
    root = tk.Tk()
    root.title("To-Do List App")

    frame = tk.Frame(root)
    frame.pack(pady=10)

    listbox = tk.Listbox(frame, width=60, height=15)
    listbox.pack(side=tk.LEFT)

    scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    listbox.config(yscrollcommand=scrollbar.set)
    scrollbar.config(command=listbox.yview)

    def refresh():
        listbox.delete(0, tk.END)
        tasks = get_all_tasks()
        for i, t in enumerate(tasks):
            status = "✅" if t["done"] else "❌"
            listbox.insert(tk.END, f"{i}. {t['title']} | Due: {t.get('due_date','No due')} | {t.get('priority')} | {status}")

    def add():
        title = entry.get()
        if title:
            add_task(title)
            entry.delete(0, tk.END)
            refresh()

    def delete():
        try:
            index = int(listbox.get(tk.ACTIVE).split(".")[0])
            delete_task(index)
            refresh()
        except:
            pass

    def done():
        try:
            index = int(listbox.get(tk.ACTIVE).split(".")[0])
            mark_done(index)
            refresh()
        except:
            pass

    def show_stats():
        stats = get_stats()
        tk.messagebox.showinfo("Stats", f"Total: {stats['total']} | Done: {stats['done']} | Pending: {stats['pending']}")

    entry = tk.Entry(root, width=50)
    entry.pack(pady=5)

    tk.Button(root, text="Add Task", command=add).pack()
    tk.Button(root, text="Delete Task", command=delete).pack()
    tk.Button(root, text="Mark Done", command=done).pack()
    tk.Button(root, text="Stats", command=show_stats).pack()

    refresh()
    root.mainloop()
