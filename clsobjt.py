class University:
    name = ''
    roll = ''
    dept = ''
    mail = ''

    def rgstrn(self):
        print("This is registration method!")

saad = University()
saad.name = 'Saad Ahmed'
saad.roll = "1714055"
saad.dept = 'CSE'
saad.mail = 'dawnofthenewepoch@gmail.com'

abir = University()
abir.name = 'Abir Hasan'
abir.roll = '1714017'
abir.dept = 'ICT'
abir.mail = 'abirhasaniu16@mail.com'

sourav = University()
sourav.name = 'Mujahid Sourav'
sourav.roll = '1814045'
sourav.dept = 'Biology'
sourav.mail ='mujahid.iu.cse@gmail.com'


print(saad.name)
print(sourav.roll)
print(abir.dept)
print(sourav)

saad.rgstrn()
abir.rgstrn()
sourav.rgstrn()
