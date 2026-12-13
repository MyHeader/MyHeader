from main import app
from flask import render_template
from flask import request
from flask import jsonify
from werkzeug.utils import secure_filename
from exiftool import ExifToolHelper
import os


# rotas

TEMP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "temp")


@app.route("/")
def homepage():
        return render_template("index.html")
@app.route("/jpeg")
def jpegpage():
        return "<p>Pagina para o Jpeg</p>"

@app.route("/mp3")
def mp3page():
        return "<p>Pagina para o MP3</p>"

@app.route("/upload", methods=['POST'])
def upload_file():
        requisicao = request.files.get("file")
        if requisicao is None or requisicao.filename == "":
                return jsonify({"erro": "Nenhum arquivo enviado"}), 400

        os.makedirs(TEMP_DIR, exist_ok=True)
        nome = secure_filename(requisicao.filename)
        caminho = os.path.join(TEMP_DIR, nome)
        requisicao.save(caminho)

        try:
                with ExifToolHelper() as et:
                        metadados = et.get_metadata(caminho)
                info = metadados[0] if metadados else {}
                info.pop("SourceFile", None)
                info.pop("File:Directory", None)
                dados = {
                        "mensagem": "Arquivo analisado e removido",
                        "nome": nome,
                        "metadados": info,
                }
        except Exception as erro:
                dados = {
                        "mensagem": "Arquivo analisado e removido",
                        "nome": nome,
                        "metadados": None,
                        "aviso": f"Nao foi possivel ler os metadados: {erro}",
                }
        finally:
                try:
                        os.remove(caminho)
                except OSError:
                        pass

        return jsonify(dados), 200
