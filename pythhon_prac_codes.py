import json
# {key:value mapping}
a ={"name":"John",
   "age":31,
    "Salary":25000}

# conversion to JSON done by dumps() function
b = json.dumps(a)

# printing the output
print(b)
print(type(b),type(a)) #<class 'str'> <class 'dict'>

var = { 
      "Subjects": {
                  "Maths":85,
                  "Physics":90
                   }
      }
with open("sample.json","w") as p:
    json.dump(var,p) # json.dumps(obj, **options) json.dump(obj, file, **options)
    p.close()

with open("sample.json","r") as p:
    a=p.read()
    read_json2=json.load(p)
    p.close()
print(a)
read_json1=json.loads(a)
print(read_json1)
print(read_json1)

    
class Dog:
    species = "Canine" #class attribute
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Bulldog(Dog):
    def __init__(self,isVaccinated,name,age):
        super().__init__(name,age)
        self.sound="bulldooog woof"
        self.isVaccinated=isVaccinated

class guide(Bulldog):
    def __init__(self,isVaccinated,name,age):
        super().__init__(isVaccinated,name,age)
        print(f"{self.name} is a guide dog")

    
new1=Dog("woofie",2)
new2=guide(True,"woofiee",3)

from abc import ABC,abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
#a=[[1,2],[3,4],[5,[6,7]]] -> [1,2,3,4,5,6,7] python code
def flatten(lst):
    result = []
    for i in lst:
        if isinstance(i, list):
            result.extend(flatten(i))
        else:
            result.append(i)
    return result

