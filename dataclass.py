from dataclasses import dataclass

@dataclass(order=True)

class University:
    x:int
    y:int

nmbr=University(40,30)
nmbr1=University(50,20)

print(nmbr==nmbr1,nmbr,nmbr1)