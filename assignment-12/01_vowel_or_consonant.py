# Question 1: Write a program which accepts one character and checks whether it is vowel or consonant.
# Input: a
# Output: Vowel

def isVowel(ch):
    if(len(ch) == 1 and ch.lower() in 'aeiou'):
        print('Vowel')
    else:
        print('Not Vowel')

def main():
    ch = input('Enter a character : ')
    isVowel(ch)

if(__name__ == '__main__'):
    main()