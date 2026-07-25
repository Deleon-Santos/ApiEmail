import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
import os

load_dotenv()

class Notificacao:
    SMTP_SERVER = os.getenv("SMTP_SERVER")
    SMTP_PORT = int(os.getenv("SMTP_PORT"))
    EMAIL = os.getenv("EMAIL")
    SENHA = os.getenv("EMAIL_PASSWORD")
    USER_MAIL = os.getenv("USER_MAIL")

    def envia_notificacao(self, user, titulo, descricao, area, prioridade):
        try:     
            assunto = f"[{prioridade}] {titulo}"
            corpo = f"""
                            Olá, {user}!
                            Você recebeu uma nova notificação.
                            Título: {titulo}
                            Descrição: {descricao}
                            Área: {area}
                            Prioridade: {prioridade}

                            Acesse o sistema para mais detalhes.

                            Atenciosamente,
                            Equipe de desenvolvimento.
                            """
            mensagem = MIMEMultipart()
            mensagem["From"] = self.EMAIL
            mensagem["To"] = self.USER_MAIL
            mensagem["Subject"] = assunto
            mensagem.attach(MIMEText(corpo, "plain"))

            servidor = smtplib.SMTP(self.SMTP_SERVER, self.SMTP_PORT)
            servidor.starttls()
            servidor.login(self.EMAIL, self.SENHA)
            servidor.send_message(mensagem)
            servidor.quit()

            return {
                "status": "ok",
                "message": "E-mail enviado com sucesso."
            }

        except Exception as e:
            print( {
                "success": False,
                "message": str(e)
            })


    