from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Tarea en Clase</title>

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial, Helvetica, sans-serif;
}

body{

    height:100vh;

    display:flex;

    justify-content:center;

    align-items:center;

    background:linear-gradient(135deg,#0f172a,#1e3a8a,#2563eb);

    color:white;

}

.card{

    width:430px;

    padding:40px;

    border-radius:20px;

    text-align:center;

    background:rgba(255,255,255,.08);

    backdrop-filter:blur(12px);

    box-shadow:0 20px 50px rgba(0,0,0,.4);

}

h1{

    font-size:38px;

    margin-bottom:15px;

}

h2{

    color:#93c5fd;

    margin-bottom:25px;

}

p{

    color:#e5e7eb;

    line-height:1.6;

    margin-bottom:30px;

}

button{

    padding:15px 35px;

    border:none;

    border-radius:10px;

    background:#3b82f6;

    color:white;

    font-size:17px;

    cursor:pointer;

    transition:.3s;

}

button:hover{

    background:#2563eb;

    transform:scale(1.05);

}

footer{

    margin-top:30px;

    color:#cbd5e1;

    font-size:14px;

}

</style>

</head>

<body>

<div class="card">

<h1>🚀</h1>

<h2>TAREA EN CLASE</h2>

<p>

Proyecto desarrollado con <b>Flask</b> y ejecutándose correctamente mediante Docker.

</p>

<button onclick="alert('¡La aplicación funciona correctamente!')">

Verificar Aplicación

</button>

<footer>

Python • Flask • Docker

</footer>

</div>

</body>

</html>

"""

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    
    
    