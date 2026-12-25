from typing import TypedDict

# sata 保存的整个流程的数据
class Employee(TypedDict):
    name:str
    age: int

employee = Employee(name = "李洪洋",age = 26)

if __name__== '__main__':
    print(employee)