from flask import Flask, jsonify, request, send_file, render_template
from repository.database import db
from db_models.payment import Payment
from datetime import datetime, timedelta
from payments.pix import Pix

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'SECRET_KEY_WEBSOCKET'

db.init_app(app)

#criação do pagamento
@app.route('/payments/pix', methods=['POST'])
def create_payment_pix():
    data = request.get_json()

    #validações
    if 'value' not in data:
        return jsonify({"message": "Invalid value"}), 400
    #vai capturar o horario atual e somar com 30 minutos para o pagamento ser feito nos proximos 30 min
    expiration_date = datetime.now() + timedelta(minutes=30)

    new_payment = Payment(value=data['value'], expiration_date=expiration_date)

    pix_obj = Pix()
    data_payment_pix = pix_obj.create_payment()
    new_payment.bank_payment_id = data_payment_pix["bank_payment_id"]
    new_payment.qr_code = data_payment_pix["qr_code_path"]

    db.session.add(new_payment)
    db.session.commit()
    return jsonify({"message": "The payment has been created", 
                    "payment": new_payment.to_dict()})

#enviar a imagem
@app.route("/payments/pix/qr_code/<file_name>", methods=["GET"])
def get_image(file_name):
    return send_file(f"static/img/{file_name}.png", mimetype='image/png')


#Confirmação de pix, webhook
@app.route('/payments/pix/confirmation', methods=['POST'])
def pix_confirmation():
    return jsonify({"message": "The payment has been confirmed"})

#Visualização para user
@app.route('/payments/pix/<int:payment_id>', methods=['GET'])
def payment_pix_page(payment_id):
    payment = Payment.query.get(payment_id)

    """Tornando as informações da tela, dados dinâmicos, que mudam de acordo com cada pagamento
        host = é a url de acesso do servidor
        qr_code = o caminho da imagem
    """
    print(payment.qr_code)
    return render_template('payment.html', payment_id=payment.id, value=payment.value, host="http://127.0.0.1:5000", qr_code=payment.qr_code) #sempre utilizar o nome da pasta templates

if __name__ == "__main__":
    app.run(debug=True)