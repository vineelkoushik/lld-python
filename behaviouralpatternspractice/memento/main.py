from originator import Org
from caretaker import His
h=His()
o=Org("")
o.write("Hello")
h.save(o.save())
o.write(" World")
h.save(o.save())
tm = h.undo()
if tm is not None:
    o.restore(tm)
print("After Undo:", o.get())
tm = h.redo()
if tm is not None:
    o.restore(tm)
print("After Redo:", o.get())
tm = h.redo()
if tm is not None:
    o.restore(tm)
print("After Redo Again:", o.get())