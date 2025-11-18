
from flask import Flask, render_template_string, request

app = Flask(__name__)

@app.route("/profile")
def profile():
    username = request.args.get("username", "")
    template = """
    <h1>Welcome</h1>
    <p>User: {{ username }}</p>
    """
    return render_template_string(template, username=username)

if __name__ == "__main__":
    app.run(debug=True)
