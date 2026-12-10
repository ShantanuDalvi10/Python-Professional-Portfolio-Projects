from flask import Flask
from routes.colour_routes import color
import os

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

app.register_blueprint(color)






if __name__ == "__main__":
    app.run(debug=True)