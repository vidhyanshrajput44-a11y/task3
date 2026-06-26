import random
import string

def generate_password(length):
    """Generates a random password of the specified length."""
    # Define the characters to choose from (letters, digits, punctuation)
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate the password
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("Welcome to the Password Generator!")
    
    while True:
        try:
            length_str = input("Please specify the desired length of the password: ")
            length = int(length_str)
            if length <= 0:
                print("Length must be a positive integer. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")

    password = generate_password(length)
    
    print("\nGenerated Password:")
    print(password)

if __name__ == "__main__":
    main()
