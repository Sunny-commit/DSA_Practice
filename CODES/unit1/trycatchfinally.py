#‘ZeroDivisionError

"""marks = 10000
a = marks / 0
print(a)"""
#TypeError:
""" x = 5
y = "hello"
z = x + y  """




#try catch block to resolve it:
x = 5
y = "hello"
try:
    z = x + y
except TypeError:
    print("Error: cannot add an int and a str")

#index is out of bound and handle the corresponding exception.
a = [1, 2, 3]
try: 
    print ("Second element = %d" %(a[1]))

    print ("Fourth element = %d" %(a[3]))

except:
    print ("An error occurred")


#Catching specific exceptions in the Python
    def fun(a):
        if a < 4:
            b = a/(a-3)
            print("Value of b = ", b)
    

try:
    fun(3)
    fun(5)
except ZeroDivisionError:
    print("ZeroDivisionError Occurred and Handled")
except NameError:
    print("NameError Occurred and Handled")

#Return a module of built-in exceptions,functins and attributes.
#dir allows us to list these attributes as strings.
print(dir(locals()['__builtins__']))
# we can handle these built-in errors
""" Regardless of the exception, the finally block is executed and prints “This is always executed.” """
try:
    k = 5//0 
    print(k)

except ZeroDivisionError:
    print("Can't divide by zero")

finally:
    print('This is always executed')

    
    
