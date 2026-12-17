# import our own module (m38_serverX.py)
import m38_serverX

def main():
    print('Inside main : ', __name__)

    m38_serverX.display()

# when this file is run directly, __name__ is "__main__"
if __name__ == "__main__":
    main()