# Client — creates strategies and swaps them at runtime
from disc import  Ds
from bill5k import Bill5k
from bill10k import Bill10k

tk=Bill10k()
fk=Bill5k()
ds=Ds(tk)
ds.process()
ds.set(fk)
ds.process()
