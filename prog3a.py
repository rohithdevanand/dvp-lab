s=input('enter the sentene: ')
w,d,u,l=0,0,0,0
lw=s.split()
w=len(lw)
for c in s:
    if c.isdigit():
        d=d+1
    elif c.isupper():
        u=u+1
    elif c.islower():
        l=l+1
print('the number of words:',w)
print('the number of digits:',d)
print('the number of uppercase letters:',u)
print('the number of lowercase letters:',l)