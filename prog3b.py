import difflib
text1=input('enter text 1:')
text2=input('enter text 2:')
text3=input('enter text 3:')
sequence=difflib.SequenceMatcher(isjunk=None,a=text1,b=text2)
difference=sequence.ratio()*100
difference=round(difference,1)
print(str(difference),'%match')