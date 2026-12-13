# module: when this file is imported, __name__ is the module's file name: serverX
def display():
    print('Inside display : ', __name__)