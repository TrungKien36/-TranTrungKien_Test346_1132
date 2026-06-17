class PlayfairCipher:
    def __init__(self):
        pass

    def create_playfair_matrix(self, key):
        """
        Create a 5x5 Playfair matrix from the given key.
        Replace "J" with "I" in the key.
        """
        key = key.upper().replace("J", "I")
        
        # SỬA LỖI: Chỉ giữ lại các ký tự duy nhất của key theo đúng thứ tự xuất hiện
        unique_key = []
        for letter in key:
            if letter not in unique_key and letter.isalpha():
                unique_key.append(letter)
                
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"  # Loại bỏ J
        
        # Thêm các ký tự còn lại của bảng chữ cái vào sau key
        for letter in alphabet:
            if letter not in unique_key:
                unique_key.append(letter)
                
        # Chuyển mảng 25 ký tự thành ma trận 5x5
        playfair_matrix = [unique_key[i:i+5] for i in range(0, 25, 5)]
        return playfair_matrix

    def find_letter_coords(self, matrix, letter):
        """Find the row and column of a letter in the matrix"""
        for row in range(5):
            for col in range(5):
                if matrix[row][col] == letter:
                    return row, col
        return None

    def playfair_encrypt(self, plain_text, matrix):
        """Encrypt plaintext using Playfair cipher"""
        plain_text = plain_text.upper().replace("J", "I")
        
        # Chuẩn hóa chuỗi đầu vào (Xử lý các cặp ký tự trùng nhau như 'LL' -> 'LX L')
        prepared_text = ""
        i = 0
        while i < len(plain_text):
            prepared_text += plain_text[i]
            if i + 1 < len(plain_text):
                if plain_text[i] == plain_text[i+1]:
                    prepared_text += "X"  # Chèn X vào giữa 2 ký tự trùng nhau trong cùng cặp
                    i += 1
                else:
                    prepared_text += plain_text[i+1]
                    i += 2
            else:
                i += 1
                
        if len(prepared_text) % 2 != 0:
            prepared_text += "X"  # Thêm X nếu độ dài chuỗi lẻ
            
        encrypted_text = ""
        
        # Thực hiện mã hóa từng cặp
        for i in range(0, len(prepared_text), 2):
            pair = prepared_text[i:i+2]
            
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])
            
            if row1 == row2:  # Cùng hàng -> Dịch phải
                encrypted_text += matrix[row1][(col1 + 1) % 5] + matrix[row2][(col2 + 1) % 5]
            elif col1 == col2:  # Cùng cột -> Dịch xuống
                encrypted_text += matrix[(row1 + 1) % 5][col1] + matrix[(row2 + 1) % 5][col2]
            else:  # SỬA LỖI: Khác hàng khác cột -> Quy tắc hình chữ nhật chuẩn
                encrypted_text += matrix[row1][col2] + matrix[row2][col1]
                
        # Lệnh return nằm NGOÀI vòng lặp for để lấy toàn bộ chuỗi kết quả
        return encrypted_text

    def playfair_decrypt(self, cipher_text, matrix):
        """Decrypt ciphertext using Playfair cipher"""
        cipher_text = cipher_text.upper().replace("J", "I")
        decrypted_text = ""
        
        for i in range(0, len(cipher_text), 2):
            pair = cipher_text[i:i+2]
            row1, col1 = self.find_letter_coords(matrix, pair[0])
            row2, col2 = self.find_letter_coords(matrix, pair[1])
            
            if row1 == row2:  # Cùng hàng -> Dịch trái
                decrypted_text += matrix[row1][(col1 - 1) % 5] + matrix[row2][(col2 - 1) % 5]
            elif col1 == col2:  # Cùng cột -> Dịch lên
                decrypted_text += matrix[(row1 - 1) % 5][col1] + matrix[(row2 - 1) % 5][col2]
            else:  # Khác hàng khác cột -> Hình chữ nhật
                decrypted_text += matrix[row1][col2] + matrix[row2][col1]
        
        return decrypted_text