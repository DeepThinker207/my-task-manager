from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        task_name = request.form["task_name"]
        task_priority = request.form["priority"]

        if task_name != "":

            task = {
                "name": task_name,
                "priority": task_priority
            }

            tasks.append(task)

            print("New task added:", task_name)

        return redirect("/")

    return render_template("index.html", tasks=tasks)


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)