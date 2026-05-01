from flask import Flask, render_template_string

app = Flask(__name__)

VERSION = "GREEN ENVIRONMENT"
COLOR = "#16a34a"

html_page = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Blue-Green Deployment 123</title>
<style>
body{
    margin:0;
    font-family:Arial, sans-serif;
    background:linear-gradient(135deg,#0f172a,#1e293b);
    color:white;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}
.card{
    background:rgba(255,255,255,0.08);
    padding:40px;
    border-radius:20px;
    box-shadow:0 8px 20px rgba(0,0,0,0.3);
    text-align:center;
    width:420px;
}
.badge{
    background: {{ color }};
    padding:10px 20px;
    border-radius:50px;
    display:inline-block;
    font-weight:bold;
    margin-bottom:20px;
}
h1{
    margin:10px 0;
    font-size:32px;
}
p{
    color:#cbd5e1;
    font-size:16px;
}
button{
    margin-top:20px;
    padding:12px 24px;
    border:none;
    border-radius:10px;
    background: {{ color }};
    color:white;
    font-size:16px;
    cursor:pointer;
}
button:hover{
    opacity:0.9;
}
</style>
</head>
<body>

<div class="card">
    <div class="badge">{{ version }}</div>
    <h1>Blue-Green Deployment 123</h1>
    <p>Automated CI/CD using Jenkins, Docker & Kubernetes</p>
    <p>Automated CI/CD using Jenkins, Docker & Kubernetes</p>
    <button onclick="location.reload()">Refresh</button>
</div>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html_page, version=VERSION, color=COLOR)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)