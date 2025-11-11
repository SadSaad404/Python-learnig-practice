from abc import ABC, abstractmethod
class MobileTransaction(ABC):
    def __init__(self):
        print("This is parent constructor")

    def parent_method(self):
        print("This is parent method")

    @abstractmethod
    def send_money(self):
        pass

class Bkash(MobileTransaction):
    def __init__(self): #override
        print("This is Bkash constructor")

    def parent_method(self):
        print("This is Bkash method")

    def send_money(self,phone,amoun,fee,pin,finger):
        print(phone,amoun,fee,pin,finger)

class Nexus(MobileTransaction):
    def __init__(self): #override
        print("This is Nexus constructor")

    def parent_method(self):
        print("This is Nexus method")

    # def send_money_nexus(self,phone,amoun,fee,pin,otp):
    #     print(phone,amoun,fee,pin,otp)

b = Bkash()
# b.parent_method()
# b.send_money_bkash('01968820460',100,20,12345,1)

# n=Nexus()
# n.parent_method()
# n.send_money_nexus('01746495937',100,11,654321,35467)