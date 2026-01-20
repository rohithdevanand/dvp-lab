def bitodec(b):
    return int(b,2)
bnum=input('enter the binary number: ')
dnum=bitodec(bnum)
print('the decimal number is: ',dnum)

def octtohex(o):
    return hex(int(o,8))
onum=input('enter the octal number: ')
hnum=octtohex(onum)
print('the hexadecimal number is: ',hnum[2:].upper())