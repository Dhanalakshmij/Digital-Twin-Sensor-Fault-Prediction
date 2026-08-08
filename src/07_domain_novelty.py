physical=[50,51,52,60,62]
twin=[50,50.5,51.5,52,53]
errors=[abs(a-b) for a,b in zip(physical,twin)]
print("Deviation:",errors)
print("Fault flags:",[e>5 for e in errors])
