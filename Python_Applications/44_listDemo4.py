
#Using range (loop over the index numbers)

a = [11,21,51,101,111]

for i in range(0,len(a),1):
    print(a[i])


#Using a plain for loop (loop over the values directly)
print('>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>')
for i in a:
    print(i)

print('>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>')
#Bonus: both index and value together
for i, x in enumerate(a):
    print(i, x)