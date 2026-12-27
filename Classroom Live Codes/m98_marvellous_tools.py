# What it does: A module holding our own filterX, mapX and reduceX. It is imported by 97 and prints nothing.
#
# Output:
#   (nothing)

def filterX(task, elements):
    result = []

    for no in elements:
        flag = task(no)

        if flag == True:
            result.append(no)

    return result

def mapX(task,elements):
    result = []
    for no in elements:
        ret = task(no)
        result.append(ret)

    return result

# [3,5,7,9]
def reduceX(task,elements):
    ret = 0
    for no in elements:
        ret = task(ret, no)
        
    return ret