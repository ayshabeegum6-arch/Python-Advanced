# # Given a list of integers, create a new list where all negative numbers are replaced with 0.
# # Input: [4, -3, 2, -1] → Output:[4,0,2,0]
l= [4, -3, 2, -1]
l1=[]

for i in l:
    if i<0:
        print(l1[i]==0)
    else:
       print(i)

print(l1)

# Print pattern
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3
# 1 2
# 1
# n=4
#
#
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()
#
#