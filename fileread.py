# f=open('file.txt',"r")         #read the file
# s=f.read()
# print(s)


# f=open("file.txt","r")          ##read every line from text in list
# s=f.readlines()
# print(s)


# f=open("file.txt","r")          #read upto character define in read
# s=f.read(18)
# print(s)

# f=open("file.txt","r")          #read single line from text
# s=f.readlines()
# print(s)


#write a program to find the no of lines in a file

# f=open("file.txt","r")
# v=f.readlines()
# print(len(v))


# #write a program to find the no of words in a file
# # f=open("file.txt","r")
# # v=f.read()
# s=v.split()
# # print(len(s))


#
# f=open("p.txt","w")              #non existing file
# w=f.write("ammukutiamma\n")
# w=f.write("madhavikutyamma\n")
# w=f.write("mayavi")
#
#
# f=open("file.txt","w")              #existing file
# w=f.write("ammukutiamma\n")
# w=f.write("madhavikutyamma\n")
# w=f.write("mayavi")


# f=open("f.txt","w")
# content="""aaaaaaaaaaahhhhhhhhhhhhhhhhsssssssssssssssssjg
# sdffdfsdfdffssfsffsddysssuusduuduyuuuuuuuuuuuu
# sfgfsmmmmmmmmmmmmmmmjgshfsfhshfhdfdhgdd
# gggggggggggggggggggggggggggggg"""
# w=f.write(content)


# APPEND


# f=open("k.txt","a")
# f.write("njn pedichupoyi")
# f.close()

#WRITE A PROGRAM TO READ THE CONTENT FROM A TEXT FILE AND APPEND THAT CONTENT INTO ANOTHER TEXT FILE

# f=open("p.txt","r")
# v=f.read()
# f=open("k.txt","a")
# f.write(v)
# f.close()

# f=open("p.txt","a+")
# f.write("bhavaniyamma")
# f.seek(0,0)
# s=f.read()
# print(s)

# import os
# os.remove("bvb.txt")

#MENU DRIVEN-FILE OPERATION

# def file_write():
#     file_name=input("enter the filename")
#     f=open(file_name,"w")
#     content=input("enter the content")
#     f.write(content)
#     f.close()
#     return
#
# def file_read():
#     file_name=input("enter the filename")
#     f=open(filename,"r")
#     s=f.read()
#     print(s)
#     f.close()
#     return
#
# def file_append():
#     file_name=input("enter the filename")
#     f=open(file_name,"a")
#     content=input("enter the content")
#     f.write(content)
#     f.close()
#     return
#
# def file_search():
#     file_name=input("enter the filename")
#     f=open(file_name,"r")
#     s=f.readlines()
#     word=input("enter the word")
#     if word in s:
#         print(word,"present")
#     else:
#         print(word,"not present")
#
# def file_delete():
#     import os
#     os.remove(file_name)
#     print(file_name,"deleted")
#
#
# while(True):
#
#     print("1.write file\n2.read file\n3.append file\n4.search a word\n5.delete a file\n6.exit")
#     ch=int(input("enter the choice"))
#
#     if ch==1:
#        file_write()
#     elif ch==2:
#        file_read()
#     elif ch==3:
#         file_append()
#     elif ch==4:
#         file_search()
#     elif ch==5:
#         file_delete()
#     else:
#         exit()