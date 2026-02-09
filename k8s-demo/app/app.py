from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    app_name = os.getenv("APP_NAME", "Unknown App")
    environment = os.getenv("APP_ENV", "development")
    username = os.getenv("USERNAME", "N/A")
    password = os.getenv("PASSWORD", "N/A")

    return f"""
    <html>
    <head><title>K8s ConfigMap & Secret Demo</title></head>
    <body style='font-family:Arial; background-color:#f0f8ff; text-align:center;'>
      <h2>🚀 Kubernetes ConfigMap & Secret Demo</h2>
      <p><b>Application:</b> {app_name}</p>
      <p><b>Environment:</b> {environment}</p>
      <p><b>Username:</b> {username}</p>
      <p><b>Password:</b> {password}</p>
      <hr>
      <p>Served from Pod in Kubernetes 🧩</p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

