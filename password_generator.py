import random
import string

def generate_password(length):
    # Combine uppercase, lowercase, digits, and punctuation for a complex password
    all_characters = string.ascii_letters + string.digits + string.punctuation
    
    # Ensure the password length is at least long enough to be secure
    if length < 4:
        print("Warning: Short passwords are less secure. Recommended length is 8+ characters.")
    
    # Randomly select characters from the pool and join them together
    password = ''.join(random.choice(all_characters) for _ in range(length))
    return password

def main():
    print("--- Welcome to the DecodeLabs Password Generator 🚀 ---")
    
    try:
        # Prompt the user for the desired password length
        user_input = input("Enter the desired password length (e.g., 8, 12, 16): ")
        password_length = int(user_input)
        
        if password_length <= 0:
            print("Please enter a positive number greater than 0.")
            return

        # Generate and display the password
        secure_password = generate_password(password_length)
        print("\n🔒 Your Secure Generated Password is:")
        print(f"👉 {secure_password}\n")
        print("-------------------------------------------------------")
        
    except ValueError:
        print("Invalid input! Please enter a valid whole number for the length.")

if __name__ == "__main__":
    main()