import sys
from PyQt5.QtWidgets import QApplication, QDialog, QMessageBox
from ui.playfair import Ui_Dialog 
import requests

class MyApp(QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        
        # Kết nối sự kiện click
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/playfair/encrypt"
        payload = {
            "plain_text": self.ui.txt_input.toPlainText(),
            "key": self.ui.txt_keys.toPlainText()
        }
        
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                # SỬA Ở ĐÂY: Dùng 'encrypted_text' theo đúng API Server
                result_text = data.get("encrypted_text", "")
                self.ui.txt_output.setText(result_text) 

                msg = QMessageBox()
                msg.setIcon(QMessageBox.Information)
                msg.setText("Encrypted Successfully")
                msg.exec_()
            else:
                print("Error while calling API: Status code", response.status_code)
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/playfair/decrypt"
        payload = {
            "cipher_text": self.ui.txt_input.toPlainText(),
            "key": self.ui.txt_keys.toPlainText()
        }
        
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                # SỬA Ở ĐÂY: Dùng 'decrypted_text' theo đúng API Server
                result_text = data.get("decrypted_text", "")
                self.ui.txt_output.setText(result_text) 

                msg = QMessageBox()
                msg.setIcon(QMessageBox.Information)
                msg.setText("Decrypted Successfully")
                msg.exec_()
            else:
                print("Error while calling API: Status code", response.status_code)
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())