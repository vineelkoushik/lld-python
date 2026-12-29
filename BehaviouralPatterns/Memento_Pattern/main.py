from his import His
from texted import TextEd

te = TextEd()
hi = His()
te.write("Hello")
hi.save_state(te.save())

te.write(" World")
hi.save_state(te.save())

tm = hi.undo()
if tm is not None:
    te.restore(tm)

print("After Undo:", te.get_text())

tm = hi.redo()
if tm is not None:
    te.restore(tm)

print("After Redo:", te.get_text())

tm = hi.redo()
if tm is not None:
    te.restore(tm)

print("After Redo Again:", te.get_text())