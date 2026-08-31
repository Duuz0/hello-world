from flask import Flask, request, jsonify
from flask_cors import CORS
import jwt
import datetime
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
CORS(app) # Libera o acesso para o nosso HTML no navegador

app.config['SECRET_KEY'] = 'chave_secreta_da_aula'

# Função para conectar ao banco do XAMPP
def get_conexao():
    return mysql.connector.connect(
        host="localhost",
        user="root",        # Padrão do XAMPP
        password="@Hugon26",        # Padrão do XAMPP é vazio
        database="aula_enem"
    )

# 1. ROTA DE CADASTRO (Para criarmos um usuário de teste)
@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    dados = request.json
    email = dados.get('email')
    senha = dados.get('senha')
    
    # Transforma a senha em hash antes de salvar
    senha_segura = generate_password_hash(senha) 

    conexao = get_conexao()
    cursor = conexao.cursor()
    
    try:
        sql = "INSERT INTO usuarios (email, senha_hash) VALUES (%s, %s)"
        cursor.execute(sql, (email, senha_segura))
        conexao.commit()
        return jsonify({"mensagem": "Usuário criado com sucesso!"}), 201
    except mysql.connector.IntegrityError:
        return jsonify({"erro": "Email já cadastrado!"}), 400
    finally:
        cursor.close()
        conexao.close()

# 2. ROTA DE LOGIN E GERAÇÃO DO TOKEN
@app.route('/login', methods=['POST'])
def login():
    dados = request.json
    email = dados.get('email')
    senha_digitada = dados.get('senha')

    conexao = get_conexao()
    cursor = conexao.cursor(dictionary=True)
    
    cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
    usuario = cursor.fetchone()
    
    cursor.close()
    conexao.close()

    # Valida se achou o usuário E se a senha confere com o hash
    if usuario and check_password_hash(usuario['senha_hash'], senha_digitada):
        token = jwt.encode({
            'id': usuario['id_U'],
            'email': usuario['email'],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1)
        }, app.config['SECRET_KEY'], algorithm="HS256")
        
        return jsonify({"token": token}), 200
    
    return jsonify({"erro": "Credenciais inválidas"}), 401

# 3. ROTA PROTEGIDA (Onde a mágica acontece)
@app.route('/area-estudos', methods=['GET'])
def area_estudos():
    token_completo = request.headers.get('Authorization')
    
    if not token_completo:
        return jsonify({"erro": "Token não fornecido"}), 401
    
    try:
        token = token_completo.split(" ")[1] 
        dados = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
        return jsonify({"mensagem": f"Acesso liberado para {dados['email']}!"}), 200
        #return jsonify({
    #"mensagem": "Sucesso", 
    #"aluno_logado": dados['email']
#}), 200

    except jwt.ExpiredSignatureError:
        return jsonify({"erro": "Token expirado"}), 401
    except jwt.InvalidTokenError:
        return jsonify({"erro": "Token inválido"}), 401

# ROTA DE TESTE: O Front-end chama aqui para saber se o banco está vivo
@app.route('/status-banco', methods=['GET'])
def status_banco():
    try:
        # Tenta abrir a conexão
        conexao = get_conexao()
        if conexao.is_connected():
            conexao.close() # Fecha logo em seguida, pois foi só um teste
            return jsonify({
                "status": "sucesso", 
                "mensagem": "Tudo certo! O Python conseguiu acessar o MySQL."
            }), 200
    except Exception as erro:
        # Se o XAMPP estiver desligado ou a senha errada, cai aqui
        return jsonify({
            "status": "erro", 
            "mensagem": f"Falha ao conectar no banco: {str(erro)}"
        }), 500

if __name__ == '__main__':
    # Roda o servidor na porta 5000
    app.run(debug=True, port=5000)