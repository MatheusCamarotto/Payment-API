import uuid
import qrcode

class Pix():
    def __init__(self):
        pass

        """base_dir
        variavel criada para poder criar os testes unitarios. 
        O base dir adicionado ao path da imagem salva, não ira interferir
        na aplicação real por ser uma var com str vazia.
        Porém no contexto dos testes, irá ser efetivo por poder passar por
        parametro o "../" e assim permitir com que seja visualizado as pastas
        na raiz do projeto.
        """
    def create_payment(self, base_dir=""):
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
        img.save(f'{base_dir}static/img/qrcode_payment_{bank_payment_id}.png')

        return {
            'bank_payment_id': bank_payment_id,
            'qr_code_path': f"qrcode_payment_{bank_payment_id}"  
        }