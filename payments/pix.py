import uuid
import qrcode

class Pix():
    def __init__(self):
        pass

    def create_payment(self):
        """pagamento na instituição financeira

            Pelo fato de não haver nenhuma integração com instituição financeira,
            há a necessidade de simular o pagamento com informações, como o id
            do banco e código qr do pagamento da instituição.
        """
        bank_payment_id = str(uuid.uuid4())

        #qr code
        hash_payment = f'hash payment_{bank_payment_id}'
        img = qrcode.make(hash_payment)
        #salva a imagem como arquivo png
        img.save(f'static/img/qrcode_payment_{bank_payment_id}.png')

        return {
            'bank_payment_id': bank_payment_id,
            'qr_code_path': f"static/img/qrcode_payment_{bank_payment_id}"  
        }