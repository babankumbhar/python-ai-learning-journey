# Writ a program which accets one character and checks whether it is vowel or consonant.

def VowelOrConsonant(Value):
    if Value.lower() in ['a', 'e', 'i', 'o', 'u']:
        return "Vowel"
    elif Value.isalpha():
        return "Consonant"
    else:
        return False

def main():
    Char = input("Enter a character: ")
    if len(Char) != 1:
        print("Please enter only one character.")
        return
    Result = VowelOrConsonant(Char)
    if Result == "Vowel":
        print(Char, "is a vowel.")
    elif Result == "Consonant":
        print(Char, "is a consonant.")
    else:
        print("Invalid input. Please enter an alphabetic character.")

if __name__ == "__main__":
    main()