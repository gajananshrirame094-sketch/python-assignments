# what is the purpose of getsizeof()
# what is memory size different for different data types 

import sys

a=10
b="hello its me "
c=[10,20,30]

print("Interger:",sys.getsizeof(a))
print("String:",sys.getsizeof(b))
print("List:",sys.getsizeof(c))


