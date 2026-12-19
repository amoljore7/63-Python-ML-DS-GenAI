data = [10,20,30,40,50,60]

for item in data: # this is always start only from 0. 
    print(item)

print('>>>>>>>>>>>')

for i in range(0, len(data), 1): #flexible you can start from any index by passing start value
    print(data[i])