# def delete(roll):
#     with open("temp.csv","r+") as file:
#         originalContent = file.readlines().strip()
#         print(originalContent)
#         newContent = open("temp1.csv",'w+')
#         for line in originalContent:
#             if(line[0] != str(roll)):
#                 newContent.write(line)
#         newContent.close()

#     newContent = open("temp1.csv",'r')
#     with open("temp.csv","w") as file:
#         file.write(newContent.read())