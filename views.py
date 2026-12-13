from main import app
from flask import render_template


# rotas

@app.route("/")
def homepage():
        return render_template("index.html")
@app.route("/jpeg")
def jpegpage():
        return "<p>Pagina para o Jpeg</p>"

@app.route("/mp3")
def mp3page():
        return "<p>Pagina para o MP3</p>"

# @app.route("/upload", methods=['POST'])
#def upload_file(){
#        return "upload"
#}
