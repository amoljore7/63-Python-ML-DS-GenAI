# Question 8: Module file. Run it directly, then import it from 08_name_client.py and compare __name__.

def Display():
    print("Inside Display, __name__ is", __name__)

print("This line always runs. __name__ is", __name__)

if __name__ == "__main__":
    print("This code runs only when the file is run directly")
    Display()
