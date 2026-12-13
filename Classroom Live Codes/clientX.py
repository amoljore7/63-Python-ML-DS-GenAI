# import our own module (serverX.py)
import serverX

def main():
    print('Inside main : ', __name__)

    serverX.display()

# when this file is run directly, __name__ is "__main__"
if __name__ == "__main__":
    main()