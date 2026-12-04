from flask import Flask, request, jsonify, render_template
from cipher.caesar import CaesarCipher
app = Flask(__name__)


# caaesar_cipher = CaesarCipher()

# @app.route('/api/caesar/encrypt', methods=['POST'])
# def caesar_encrypt():
#     data = request.json
#     plain_text = data['plain_text']
#     key = int(data['key'])
#     encrypted_text = caaesar_cipher.encrypt_text(plain_text, key)
#     return jsonify({'encrypted_message': encrypted_text})

# @app.route('/api/caesar/decrypt', methods=['POST'])
# def caesar_decrypt():
#     data = request.json
#     cipher_text = data['cipher_text']
#     key = int(data['key'])
#     decrypted_text = caaesar_cipher.decrypt_text(cipher_text, key)
#     return jsonify({'decrypted_message': decrypted_text})

# ------------------------------------------
# from lab2.cipher.vigenere import VigenereCipher

# vigenere_cipher = VigenereCipher()

# @app.route('/api/vigenere/encrypt', methods=['POST'])
# def vigenere_encrypt():
#     data = request.json
#     plain_text = data['plain_text']
#     key = data['key']
#     encrypted_text = vigenere_cipher.vigenere_encrypt(plain_text, key)
#     return jsonify({'encrypted_message': encrypted_text})

# @app.route('/api/vigenere/decrypt', methods=['POST'])
# def vigenere_decrypt():
#     data = request.json
#     cipher_text = data['cipher_text']
#     key = data['key']
#     decrypted_text = vigenere_cipher.vigenere_decrypt(cipher_text, key)
#     return jsonify({'decrypted_message': decrypted_text})

# ------------------------------------------

# from cipher.railfence.railfence_cipher import RailFenceCipher

# railfence_cipher = RailFenceCipher()

# @app.route('/api/railfence/encrypt', methods=['POST'])
# def encrypt():
#     data = request.json
#     plain_text = data['plain_text']
#     key = int(data['key'])
#     encrypted_text = railfence_cipher.rail_fence_encrypt(plain_text, key)
#     return jsonify({'encrypted_text': encrypted_text})

# @app.route('/api/railfence/decrypt', methods=['POST'])
# def decrypt():
#     data = request.json
#     cipher_text = data['cipher_text']
#     key = int(data['key'])
#     decrypted_text = railfence_cipher.rail_fence_decrypt(cipher_text, key)
#     return jsonify({'decrypted_text': decrypted_text})

# ------------------------------------------
# from cipher.playfair import PlayFairCipher

# playfair_cipher = PlayFairCipher()

# @app.route('/api/playfair/creatematrix', methods=['POST'])
# def playfair_creatematrix():
#     data = request.json
#     plain_text = data['plain_text']
#     key = data['key']
#     playfair_matrix = playfair_cipher.create_playfair_matrix(key)
#     return jsonify({'playfair_matrix': playfair_matrix})

# @app.route('/api/playfair/encrypt', methods=['POST'])
# def playfair_encrypt():
#     data = request.json
#     plain_text = data['plain_text']
#     key = data['key']
#     playfair_matrix = playfair_cipher.create_playfair_matrix(key)
#     encrypted_text = playfair_cipher.playfair_encrypt(plain_text, playfair_matrix)
#     return jsonify({'encrypted_text': encrypted_text})

# @app.route('/api/playfair/decrypt', methods=['POST'])
# def playfair_decrypt():
#     data = request.json
#     cipher_text = data['cipher_text']
#     key = data['key']
#     playfair_matrix = playfair_cipher.create_playfair_matrix(key)
#     decrypted_text = playfair_cipher.playfair_decrypt(cipher_text, playfair_matrix)
#     return jsonify({'decrypted_text': decrypted_text})

#------------------------------------------------
# from cipher.transposition import TranspositionCipher
# transposition_cypher = TranspositionCipher()    

# @app.route('/api/transposition/encrypt', methods=['POST'])
# def transposition_encrypt():
#     data = request.json
#     plain_text = data['plain_text']
#     key = int(data['key'])
#     encrypted_text = transposition_cypher.encrypt(plain_text, key)
#     return jsonify({'encrypted_text': encrypted_text})

# @app.route('/api/transposition/decrypt', methods=['POST'])
# def transposition_decrypt():    
#     data = request.json
#     cipher_text = data['cipher_text']
#     key = int(data['key'])
#     decrypted_text = transposition_cypher.decrypt(cipher_text, key)
#     return jsonify({'decrypted_text': decrypted_text})

#--------------------------------------------------
@app.route('/')
def home():
    return render_template('index.html')

@app.route("/caesar")
def caesar():
    return render_template('caesar.html')

@app.route("/encrypt", methods=['POST'])
def caesar_encrypt(): 
    text = request.form['inputPlainText']
    key = int(request.form['inputKeyPlain'])
    Caesar = CaesarCipher()
    encrypted_text = Caesar.encrypt_text(text, key)
    return f"text: {text} <br> key: {key} <br> encrypted text: {encrypted_text}"

@app.route("/decrypt", methods=['POST'])
def caesar_decrypt():
    text = request.form['inputCipherText']
    key = int(request.form['inputKeyCipher'])
    Caesar = CaesarCipher()
    decrypted_text = Caesar.decrypt_text(text, key)
    return f"text: {text} <br> key: {key} <br> decrypted text: {decrypted_text}"

if __name__ == '__main__':
    app.run(host="0.0.0.0", port = 5000, debug=True)