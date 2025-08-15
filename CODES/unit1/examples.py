n=10
for i in range(0,n+1):
    print('welcome' 'to',i,i,i,sep='-',end='\n')



"""
def show():
    "hai hello this is function"
    #global var
    #var="morning"
    print("var in function=",var)


var="good"
show()

print("outside the function var =",var)

var="Fantastic"
print("after chaning at outside=",var) """

def get_values():
    yield 42
    yield 'hello'
    yield [1, 2, 3]
 
# Test code
result = get_values()
print(next(result))  # should print 42
print(next(result))  # should print 'hello'
print(next(result))  # should print [1, 2, 3]
#print(next(result))


def multiple():
    operation = "Sum" 
    total = 5+10
    return operation, total;

operation, total = multiple()

print(operation, total)
print("it is number=",total)
#Output = Sum 15




file = open("mynewfile.txt", "w")
file.write("Hello, World!")
print("file created check it in respective folder")
file.close()
