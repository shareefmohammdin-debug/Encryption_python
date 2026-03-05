import string 

def encrypt(masige, shift):
    alphabet = string.ascii_lowercase

    encrypted_masige = ""

    for litter in masige :
        if litter.lower() in alphabet :
            indix_alpha = alphabet.index(litter.lower())
            num_indyix = (indix_alpha + shift) % 26 
            litter_encrypt = alphabet[num_indyix] 

            if litter.isupper() :
                litter_encrypt = litter_encrypt.upper()
            encrypted_masige += litter_encrypt
        else:
            encrypted_masige += litter

    print(f'the encrptrd messabe is: \n {encrypted_masige}')

while True:
    print('welcom to encryption') 
    user_messabe = input('read the message: ')
    kay = int(input('give the kay: '))

    encrypt(masige=user_messabe,shift=kay)

    back = input('if you want break write "yes"')
    if back == "yes":
        break
