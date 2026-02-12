# s="""John is 18 and Sam is 30
# Mike is 54 and Joseph is 80"""
#
# import re
# names=re.findall(r'[A-Z][a-z]+',s)
# print("Names",names)
#
# ages=re.findall(r'0-9]{2}',sr'[)
# print("Ages",ages)
#
# s="abd abcd abccd abcccd abed"
# import re
# m=re.findall(r'abc{1,3}d',s)
# print(s)

#given a string
# s="sat pat cat rat mat bat"

#find all words strarting with  s,p,or r and ends at 'at'

# import re
# words=re.findall(r'[spr]at',s)
# print(words)
#find all words strarting with except s,p,or r and ends at 'at'
import re
# words=re.findall(r'[^spr]at',s)
# print(words)
#given a string s="the quick brown fox jumps over the lazy dog".
# find 3or 4or 5 letter words from the string
# import re
# words=re.findall(r'[a-z]{3,5}',s)
# print(words)

#
# #given a string
# s="123 1234 12345 123456 1234567 12345678"
# # find 3,4,5 digit numbers from the string
# import re
# words=re.findall(r'\d{3,5}',s)
# print(words)

s="hello world #hello#world 1hello2hello3 hello:world hello world _hello_world"
m=re.findall(r'\bhello\b',s)
print(m)