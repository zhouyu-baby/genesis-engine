# Import the Flask tool from the library we just installed
from flask import Flask, render_template

# Create an instance of our web application
# Think of this as creating the main "server computer" for our base
app = Flask(__name__)

# Define a rule: When someone visits the main page of our website ("/")...
@app.route("/")
def index():
    # ...run this function. Its job is to find our HTML file and show it to the user.
    # "render_template" is a Flask function that looks inside the "templates" folder.
    return render_template("index.html")

# This is the section that allows us to run the server directly for testing
if __name__ == "__main__":
    # The debug=True part means the server will automatically restart when we save new code.
    app.run(debug=True)