# while True:
#     try:
#         def chufa():
#             x = int(input("请输入被除数:"))
#             y = int(input("请输入除数:"))
#             print(x / y)
#         chufa()
#     except () as e:       # except Exception as e:
#         print(e)
#         print("除数不能为0 ，请重新输入除数")
#     else:
#         break
# try:
#  print('A simple task')
# except:
#  print('What? Something went wrong?')
# else:
#  print('Ah ... It went as planned.')

def describe_person(person):
    print('Description of', person['name'])
    print('Age:', person['age'])
    try:
        print('Occupation:', person['Occupation'])
    except KeyError:
        pass


student = dict(name='jack', age=20, Occupation="occupation")
print(student)



describe_person(student)
