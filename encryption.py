import secrets

class OneTimePad:
    def __init__(self):
        self.message = None
        self.cipher = None
    
    def set_message(self, file_path:str):
        with open(file_path, 'r') as f:
            self.message = f.read()
        f.close()

    def clean_message(self):
        """
            Remove newline characters from the message. Replace with whitespace.
            Also replace any special characters that may have been introduced during the process of copying the message from the source.
        """
        self.message = self.message.replace('\n','')
        self.message = self.message.encode('cp1252').decode('utf-8')
        self.message = self.message.replace("â€˜", "'").replace("â€™", "'")
        # self.message = self.message.replace("â€œ", '"')
        # self.message = self.message.replace("â€", '"')
    
    def generate_key(self):
        
        n = len(self.message) # key length should be the same as that of message
        sample_space = range(32,127)  # ASCII character codes from space (32) to tilde (126), forming the set of characters
        # the key would be sampled from

        key = "" 
        for _ in range(n):
            k_code = secrets.choice(sample_space) # randomly sample a character code for the key
            k_char = chr(k_code)
            key += k_char
        
        # writing key into a text file
        with open('secret_key.txt', 'w') as f:
            f.write(key)
        f.close()


    def encrypt_message(self, key_file_path:str):
        cipher = ""
        # loading the key
        with open(key_file_path, 'r') as f:
            key = f.read()
        f.close()

        char_set_size = 127 - 32 # number of characters in the character set (from space to tilde)
        for i in range(len(self.message)):
            m = self.message[i]
            m_code = ord(m) # ASCII code for the ith character of the message
            k_code = ord(key[i]) # ASCII code for the ith character of the key
            c_code = (m_code-31) + (k_code-31)
            c_code = c_code + 31 if c_code <= char_set_size else (c_code - char_set_size) + 31  # cipher character code, ensuring it wraps around within the character set
            c_char = chr(c_code)
            cipher += c_char
        
        self.cipher = cipher


    def decrypt_ciphertext(self, key_file_path:str):
        message = ""
        with open(key_file_path, 'r') as f:
            key = f.read()
        f.close()

        char_set_size = 127 - 32 # number of characters in the character set (from space to tilde)
        for i in range(len(self.cipher)):
            c = self.cipher[i]
            c_code = ord(c) # ASCII code for the ith character of the cipher
            k_code = ord(key[i]) # ASCII code for the ith character of the key
            m_code = (c_code-31) - (k_code-31)
            m_code = m_code + 31 if m_code > 0 else (m_code + char_set_size) + 31 # message character code, ensuring it wraps around within the character set
            m_char = chr(m_code)
            message += m_char

        return message