"""
This program takes a plain text from the user and then encrypts it
usig the cryptosystem called RSA. Then the encrypted text is decrypted. 
Furthermore, the program save the plain text, the encrypted text
and the decrypted text in different files.
"""
import math
import random
import sys


#Prime numbers data base
prime_numbers = [2,3,5,7,11,13,17,19,23,29,
                 31,37,41,43,47,53,59,61,67,
                 71,73,79,83,89,97]
#Prime numbers data base (this big primes can be changed for changing the encryption)
big_prime_numbers = [1445536178178611370542180601184061697809040464232312187653756688408985273522144071089962267205510250338900925300463332189,
                     2349461547754640617904933322928109387536633097868406982492770803750450506076614467364358124122043431078075580051810559519]



def main():
    #Write the plain text in a file
    get_plain_text(input("Write your plain text: "))
    with open("plain_text.txt", "r") as file:
        file_read = file.read()
    #Set up
    public_key, private_key = key_generation()
    #Encrypt the text
    try:
        text_module = text_to_module(file_read)
    except ValueError:
        sys.exit("Invalid plain text")
    encrypted_text = encryption(public_key, text_module)
    #Write the encrypted text in a file
    with open("encrypted_text.txt", "w") as file:
        file.write(str(encrypted_text))
    #Decrypt the text
    decrypted_text_numeric = decryption(public_key, private_key, encrypted_text)
    decrypted_text = module_to_text(decrypted_text_numeric)
    #Write the decrypted text in a file
    with open("decrypted_text.txt", "w") as file:
        file.write(str(decrypted_text))



#Functions for encryption
def text_to_bits(text): #Function that converts text to bits
    #Text to bytes (utf-8)
    bytes = text.encode("utf-8")
    #Bytes to bits
    bits = "".join(format(byte, '08b') for byte in bytes)
    return int(bits)
    
def bits_to_module(bits): #Function that converts bits to number (mod n)
    number = int(str(bits), 2)
    return number

def text_to_module(text): #Function that converts text to number (mod n)
    bits = text_to_bits(text)
    module = bits_to_module(bits)
    return module

def encryption(public_key, x): #Function that encrypt (number to number) using RSA
    n = public_key[0]
    e = public_key[1]
    if n<=x:
        sys.exit("Too large plain text")
    encryped_text = pow(x, e, n)
    return encryped_text



#Functions for decryption
def bits_to_text(bits): #Function that converts bits to text
    bits = str(bits)
    #Padding with 0's
    while len(bits) % 8 != 0:
        bits = "0" + bits
    #Bits to bytes and bytes to text
    text = ""
    number_of_blocks = int(len(bits)/8)
    for i in range(number_of_blocks):
        byte = bytes([int(bits[8*i:8*i+8], 2)])
        text = text + byte.decode("utf-8")

    return text

def module_to_bits(module): #Function that converts some number (mod n) to bits
    return int(bin(module)[2:])

def module_to_text(module): #Function that convert some number (mod n) to text
    bits = module_to_bits(module)
    text = bits_to_text(bits)
    return text

def decryption(public_key, private_key, y): #Function that decrypt (number to number) using RSA    n = public_key[0]
    n = public_key[0]
    decrypted_text = pow(y, private_key, n)
    return decrypted_text


#Functions for set-up
def key_generation(): #Function that generates public and private keys for encryption
    #Choose two large primes
    p = big_prime_numbers[0]
    q = big_prime_numbers[1]
    #Compute n=p*q
    n = p*q
    #Compute φ(n)=(p-1)(q-1) - φ is the Euler phi function -
    φ = (p-1)*(q-1)
    #Select the public exponent e∈{1,2,...,φ-1} such that gcd(e,φ)=1
    e = φ
    while math.gcd(e,φ) != 1:
        e = random.randrange(1, φ-1)
    #Compute the private key such that d*e = 1 mod φ
    d = pow(e, -1, φ)
    #Return public and private keys
    public_key = [n, e]
    private_key = d
    return public_key, private_key

def get_plain_text(text): #Function that gets text and save it in a file
    file = open("plain_text.txt", "w")
    file.write(text)
    file.close()



if __name__ == "__main__":
    main()