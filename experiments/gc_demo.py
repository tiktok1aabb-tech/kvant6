import gc
import weakref

class Node:
    def __init__(self):
        self.next = None

gc.disable()

a = Node()
b = Node()

a.next = b
b.next = a

w = weakref.ref(a)

del a
del b

print("До сборки:", w() is not None)

gc.collect()

print("После сборки:", w() is not None)

gc.enable()