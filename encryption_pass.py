import string

def encryption(masseg, sheft):

    alphabet = string.ascii_lowercase
    the_masseg = ""

    for litter in masseg:
        if litter.lower() in alphabet:
            index_litter = alphabet.index(litter.lower())
            num_litter = (index_litter + sheft) % 26
            ncrypt_litter = alphabet[num_litter]

            if litter.isupper() :
                ncrypt_litter = ncrypt_litter.upper()
            the_masseg += ncrypt_litter

        else:
            the_masseg += litter
    
    print(' the encryption masseg is \n' + f'\t{the_masseg}')

while True:
    user_masseg = input('enter the masseg: ')
    user_kay = int(input('enter the kay: '))
    encryption(masseg=user_masseg, sheft=user_kay)

    exit = input('\n if tou want exit write \'yes\': ')
    if exit.lower() == 'yes':
        break
