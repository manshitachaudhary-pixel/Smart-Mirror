import tkinter as tk
from datetime import datetime
import json
from weather import get_weather

tasks = []

# Create the main window
window = tk.Tk()

# Window settings
window.title("Smart Mirror")
window.geometry("800x480")
window.configure(bg="black")


# SMART MIRROR TITLE
title = tk.Label(
    window,
    text="SMART MIRROR",
    font=("Arial", 28),
    fg="white",
    bg="black"
)

title.pack(anchor="nw", padx=30, pady=20)


# CLOCK & DATE
def update_clock():
    now = datetime.now()

    current_time = now.strftime("%I:%M %p")
    current_date = now.strftime("%A, %B %d, %Y")

    clock.config(text=current_time)
    date_label.config(text=current_date)

    window.after(1000, update_clock)


clock = tk.Label(
    window,
    font=("Arial", 46, "bold"),
    fg="white",
    bg="black"
)

clock.pack(anchor="ne", padx=30, pady=5)


date_label = tk.Label(
    window,
    font=("Arial", 16),
    fg="#AAAAAA",
    bg="black"
)

date_label.pack(anchor="ne", padx=30, pady=2)


# WEATHER
def update_weather():
    temperature, feels_like, condition, icon = get_weather()

    if temperature is not None:
        weather_temp.config(text=f"{temperature}°C")
        feels_like_label.config(text=f"Feels like {feels_like}°C")
    else:
        weather_temp.config(text="N/A")
        feels_like_label.config(text="Weather unavailable")

    weather_condition.config(text=condition)
    weather_icon.config(text=icon)

    window.after(600000, update_weather)


weather_title = tk.Label(
    window,
    text="WEATHER",
    font=("Arial", 24),
    fg="white",
    bg="black"
)

weather_title.place(x=70, y=220)


weather_icon = tk.Label(
    window,
    text="🌤️",
    font=("Arial", 40),
    fg="white",
    bg="black"
)

weather_icon.place(x=70, y=265)


weather_temp = tk.Label(
    window,
    text="Loading...",
    font=("Arial", 42),
    fg="white",
    bg="black"
)


weather_temp.place(x=70, y=320)

feels_like_label = tk.Label(
    window,
    text="Loading...",
    font=("Arial", 16),
    fg="white",
    bg="black"
)

feels_like_label.place(x=70, y=370)


weather_condition = tk.Label(
    window,
    text="Loading...",
    font=("Arial", 16),
    fg="white",
    bg="black"
)

weather_condition.place(x=70, y=390)


weather_location = tk.Label(
    window,
    text="Delhi",
    font=("Arial", 18),
    fg="white",
    bg="black"
)

weather_location.place(x=70, y=410)



# TO-DO LIST
todo_title = tk.Label(
    window,
    text="TO-DO",
    font=("Arial", 24),
    fg="white",
    bg="black"
)

todo_title.place(x=490, y=250)


# Container for tasks
todo_frame = tk.Frame(
    window,
    bg="black"
)

todo_frame.place(x=480, y=290)


# SAVE TASKS
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)


# CREATE TASK
def create_task(task_data):

    task = task_data["text"]
    completed = task_data["completed"]

    # Create a row for each task
    task_row = tk.Frame(
        todo_frame,
        bg="black"
    )

    task_row.pack(anchor="w", fill="x", pady=8)

    # Task label
    task_label = tk.Label(
    task_row,
    text=task,
    font=("Arial", 16),
    fg="white",
    bg="black",
    cursor="hand2",
    anchor="w"
)
    

    task_label.pack(side="left")

    # Toggle completion
    def toggle_complete(event):

        task_data["completed"] = not task_data["completed"]

        if task_data["completed"]:
            task_label.config(font=("Arial", 16, "overstrike"))
        else:
            task_label.config(font=("Arial", 16, "normal"))

        save_tasks()

    task_label.bind("<Button-1>", toggle_complete)

    # Delete task
    def delete_task():

        tasks.remove(task_data)
        task_row.destroy()
        save_tasks()

    delete_button = tk.Button(
        task_row,
        text="×",
        font=("Arial", 16),
        fg="#FF7777",
        bg="black",
        activebackground="black",
        activeforeground="white",
        bd=0,
        relief="flat",
        cursor="hand2",
        command=delete_task
    )

    delete_button.pack(side="right", padx=10)

# LOAD TASKS
def load_tasks():

    with open("tasks.json", "r") as file:
        saved_tasks = json.load(file)

    for task in saved_tasks:

        # Support old tasks.json format
        if isinstance(task, str):
            task_data = {
                "text": task,
                "completed": False
            }
        else:
            task_data = task

        tasks.append(task_data)

        create_task(task_data)


# ADD TASK
def add_task():

    task = task_input.get().strip()

    if task:

        task_data = {
            "text": task,
            "completed": False
        }

        tasks.append(task_data)

        create_task(task_data)

        task_input.delete(0, tk.END)

        save_tasks()


# TASK INPUT
task_input = tk.Entry(
    window,
    font=("Arial", 15),
    width=21,
    bg="#1A1A1A",
    fg="white",
    insertbackground="white",
    bd=0,
    relief="flat"
)

task_input.place(x=480, y=430, height=32)


# ADD BUTTON
add_button = tk.Button(
    window,
    text="+ ADD",
    font=("Arial", 12, "bold"),
    fg="black",
    bg="white",
    activebackground="#DDDDDD",
    activeforeground="black",
    bd=0,
    relief="flat",
    cursor="hand2",
    command=add_task
)

add_button.place(x=735, y=430, width=60, height=32)

# START EVERYTHING


load_tasks()
update_clock()
update_weather()

window.mainloop()