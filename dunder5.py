class Facebookregistration:
    def __init__(self,x,y):
        print("This is constructor")
        self.x=x
        self.y=y

    def __add__(self,self2):
        return self.x + self2.x  + self.y + self2.y

name="Ahmed Saad"
dob="12-12-1998"
password='1233445678'

obj2=Facebookregistration(10,20)
obj3=Facebookregistration(30,40)
obj4=Facebookregistration(50,60)

print(obj2+obj3+obj4.x+obj4.y)
print(obj2.__dir__())