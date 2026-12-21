a = 10
b = 10
print(id(a))
print(id(b))
print(id(a) == id(b))  # True, because integers are immutable and Python caches small integers