import jwt
import datetime
from flask_bcrypt import generate_password_hash
import smtplib
from email.mime.text import MIMEText
def verifica_senha(senha):

    maiuscula = False
    minuscola = False
    pcd = False
    numero = False

    for itens in senha:
        if itens.upper():
            maiuscula = True
        if itens.lower():
            minuscola = True
        if itens.isdigit():
            numero = True
        if not itens.isalnum():
            pcd = True

    if maiuscula and minuscola and pcd and numero:
        return True
    else:
        return False


def criptografa(senha):
    return generate_password_hash(senha).decode('utf-8')

def enviando_email(destinatario, assunto, mensagem):
    user = 'analaura.gregolin09@gmail.com'
    senha ='zrdg esgx pvjl bcvt'

    msg = MIMEText(mensagem)
    msg['From'] = user
    msg['To'] = destinatario
    msg['Subject'] = assunto

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(user, senha)
    server.send_message(msg)
    server.quit()

def gerar_token(id_usuario):
    payload = {'id_usuario': id_usuario, 'exp': datetime.datetime.utcnow() + datetime.timedelta(minutes=1)}
    token = jwt.encode(payload, app.config['SECRET_KEY'], algorithm='HS256')

    return token

def remover_bearer(token):
    if token.startswith('Bearer '):
        return token[len('Bearer '):]
    else:
        return token