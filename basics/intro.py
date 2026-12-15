import typing_extensions


print("Hello World")
print(5+2)
print(5*3)
print(9+4*5) #BODMAS
print((9+4)*5)
print(8*8*8)
print(8^3) #Not Power, XOR Operator
print(8**3)
print(pow(8,3))
print(8/2)
print(9/2)
print(int(8/2))
print((int(9/2))) #Floor Value or Truncate Function (rounds down to next small value)
print(9//2) #Floor Value or Truncate Function (rounds down to next small value)
print(9%2) 

if 9%2 == 0:
    print("even")
else: 
    print("odd")
    
def find_even(num) -> bool:
    if num%2 == 0:
        return True
    else:
        return False

print(find_even(33))
find_even(44) #Doesn't print anything on console as we are not printing return value


