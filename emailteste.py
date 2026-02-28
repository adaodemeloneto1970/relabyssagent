import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Dados do remetente
email_remetente = "adaodemeloneto1970@gmail.com"
senha_app = "0301Xz2s43@"

# Dados do destinatário
email_destinatario = "adaodemeloneto19702@gmail.com"

# Criando mensagem
mensagem = MIMEMultipart()
mensagem["From"] = email_remetente
mensagem["To"] = email_destinatario
mensagem["Subject"] = "Teste de envio com Python"

corpo = "Olá, este email foi enviado usando Python!"
mensagem.attach(MIMEText(corpo, "plain"))

# Conectando ao servidor Gmail
with smtplib.SMTP("smtp.gmail.com", 587) as servidor:
    servidor.starttls()
    servidor.login(email_remetente, senha_app)
    servidor.send_message(mensagem)

print("Email enviado com sucesso!")