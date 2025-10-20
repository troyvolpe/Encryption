# Created: 2025-10-15 (TV)
# This is the initial Python file for encryption

def main ():
    # All imports
    import random
    import string

    chars = " " + string.ascii_letters + string.digits + string.punctuation
    chars = list(chars)
    key = chars.copy()
    random.shuffle(key)
    print(f" Characters: {chars}")
    print(f" Key:   {key}")

    #Encryption
    plain_txt = input("Enter your message: ")
    enc_msg = ""
    
    for letter in plain_txt:
        index = chars.index(letter)
        enc_msg += key[index]

    print(f"original message: {plain_txt}")
    print(f"encrypted message: {enc_msg}")

        
    #Decryption
    dec_msg = input("Enter encrypted message: ")
    unencrypted_txt = ""

    for letter in dec_msg:
        index = key.index(letter)
        unencrypted_txt += chars[index]

    print(f"decrypted message: {unencrypted_txt}")

if __name__ == "__main__":
    main()