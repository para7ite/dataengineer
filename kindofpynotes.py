#with Statement (Context Manager)
#
newlist = [expression for item in iterable if condition == True]
expression = what to do with output of list after if condn
[x.upper() for x in fruits if "a" in x]
[len(x) for x in fruits if "a" in x]

dict comprehension
squares = {x: x*x for x in range(5)}
Generator comprehension
gen = (x*x for x in range(10))

@A
@B
def f(): pass

f = A(B(f))

def decorator(func):
    if func.__name__ == "add":
        def wrapper1(*args, **kwargs):
            print("Wrapper 1")
            return func(*args, **kwargs)
        return wrapper1
    else:
        def wrapper2(*args, **kwargs):
            print("Wrapper 2")
            return func(*args, **kwargs)
        return wrapper2
    
add = lambda a, b: a + b

| Function | Job                    | Output       |
| -------- | ---------------------- | ------------ |
| `map`    | Transform each element | List         |
| `filter` | Select some elements   | List         |
| `reduce` | Combine all elements   | Single value |

map(),filter() returns a map object (an iterator)

Examples of iterables:
map()
filter()
range()
generator


enumerate
Get index + value.

for i, val in enumerate(['a','b','c']):
    print(i, val)

zip

Iterate multiple iterables together.

names = ["A", "B"]
scores = [90, 80]

for n, s in zip(names, scores):
    print(n, s)

__name__ == "__main__"
if __name__ == "__main__":
    main()


Used to:

Prevent code from running when imported

Entry point of program

is vs ==
a == b   # value equality
a is b   # same memory object