import os
from flask import Flask, render_template, request, redirect
from datetime import datetime

app = Flask(__name__, template_folder="templatess")
To_do = []  # kola entry: {"text": "...", "date": "...", "done": False}

#----lire tasks-----#
def load_Task():
    global To_do
    try:
        with open("tasks.txt", "r") as f:
            To_do = []
            for line in f.read().splitlines():
                if line:
                    parts = line.split("||")
                    To_do.append({
                        "text": parts[0],
                        "date": parts[1],
                        "done": parts[2] == "1"
                    })
    except FileNotFoundError:
        To_do = []

#-----sauvegarder------#
def save_task():
    with open("tasks.txt", "w") as f:
        for entry in To_do:
            done_flag = "1" if entry["done"] else "0"
            f.write(f"{entry['text']}||{entry['date']}||{done_flag}\n")

#----- Route principale : affiche la page -----#
@app.route("/")
def index():
    remaining = sum(1 for entry in To_do if not entry["done"])
    return render_template("index.html", tasks=To_do, remaining=remaining, total=len(To_do))

#----- Ajouter une tâche -----#
@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    if task and task.strip():
        date_now = datetime.now().strftime("%d/%m %H:%M")
        To_do.append({"text": task.strip(), "date": date_now, "done": False})
        save_task()
    return redirect("/")

#----- Supprimer une tâche -----#
@app.route("/remove/<int:task_id>")
def remove(task_id):
    if 0 <= task_id < len(To_do):
        To_do.pop(task_id)
        save_task()
    return redirect("/")

#----- Marquer comme terminée / non-terminée -----#
@app.route("/toggle/<int:task_id>")
def toggle(task_id):
    if 0 <= task_id < len(To_do):
        To_do[task_id]["done"] = not To_do[task_id]["done"]
        save_task()
    return redirect("/")

if __name__ == "__main__":
    load_Task()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)