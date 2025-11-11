class Facebookregistration:
    def __init__(self,x,y,z,p):
        print("This is a constructor")
        self.name=x
        self.gender=y
        self.password=z
        self.dob=p

    def __str__(self):
        return self.name

name="Ahmed Saad"
dob="12-12-1998"
password='1233445678'
gender="male"
x= "yoyo"
obj1=Facebookregistration(name,gender,password,dob)
print(obj1)