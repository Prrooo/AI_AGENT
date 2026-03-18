from typing import Any, Optional, TypedDict, Union


print("working")
for x in range(5):
    print(x)

name = "Harsh"

for x in range(5):
    print(f'working {name}')

def add(a:int,b:int) ->int:
    return a+b

print(add(10,220))

# UNION

def testUnion(a:Union[int,float])->float:
    print(a)
    return a

testUnion(1)
testUnion(1.3)

# print without new Line

print("hellow",end=" ")
print("world")
print("hello")
print("world with new line")

# typed Dictionary 
# using TypedDict we can set typesafty in python 

class Movie(TypedDict):
    name:str
    year:int

instanceMovie=Movie(name="ROCKY",year=10)
# wrongInstanceMovie=Movie(name=20,year="ROCKY")
print(instanceMovie)

# Optional

# we can use Union for Optional 
# can pass multiple date type in Union

def UnionTest(a:Union[str,None]):
    if a is None:
        print("use name is not present")
    else:
        print(f'hello {a}!')

# but this is how to do this with Optional but we can pass only one date type
# in Optional

def testOptional(a:Optional[str]):
    if a is None:
        print("use name is not present")
    else:
        print(f'hello {a}!')

testOptional(None);
testOptional("Harsh")

# Any 

def AnyTest(a:Any):
    tp=type(a)
    print(f'{a} is of {tp}')


AnyTest(1)
AnyTest("1")
AnyTest(1.12)
AnyTest('1')

xy='1'

print(f' type of {xy} is {type(xy)} understand')

if type(xy)==str:
    print("wowowowowowo")


# lambda funciton 

square=lambda x : x*x
print(square(10))

addUsingLambda=lambda a,b:a+b
print(addUsingLambda(1,10))

arr=[1,2,3,4]
# what this will do is return square of each number in the list arr
print(list(map(lambda x : x*x,arr)))


temp_list=[1,2,3]
print(temp_list[-1])


