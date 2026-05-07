from flask import Flask
from flask_mail import Mail, Message

app = Flask(__name__)

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'sd8714040@gmail.com'
app.config['MAIL_PASSWORD'] = 'ckubjdswtyvuyqan'
app.config['MAIL_DEFAULT_SENDER'] = 'sd8714040@gmail.com'


mail = Mail(app)

@app.route('/send')
def send_mail():
    msg = Message(
        subject="Message",
        recipients=["duttasouvik778@gmail.com"],
        body="hello sir"
    )
    mail.send(msg)
    return "Mail sent successfully!"

if __name__ == '__main__':
    app.run(debug=True)
