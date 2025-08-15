class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __add__(self,ot):

        x=self.x+ot.x
        y=self.y+ot.y
        return (x,y)

p1=Point(1,2)
p2=Point(3,5)
print(p1+p2)
