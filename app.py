from flask import Flask
from datetime import datetime
import os

app = Flask(__name__)

@app.route('/')
def home():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    environment = os.environ.get('APP_ENV', 'development')
    return f"""
    <h1>Hello, DevOps! 👋</h1>
    <p>Built by Oluwakemisola</p>
    <p>Current time: {current_time}</p>
    <p>Environment: {environment}</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)