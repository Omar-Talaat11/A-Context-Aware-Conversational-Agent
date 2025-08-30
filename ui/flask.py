from flask import Flask, render_template, request
app = Flask("my_app")

agent_type = None
agent_executor = None

@app.route("/", methods=["GET", "POST"])
def home():
    answer = None
    if request.method == "POST":
        question = request.form["question"]
        if(type == "LangChain"):
            answer =  agent_executor.invoke({"input":question})["output"]
        else:
            answer = agent_executor.run(question)
    return render_template("index.html", answer=answer)

def beginUI(agent,type):
    global agent_executor,agent_type
    agent_type = type
    agent_executor = agent
    app.run()