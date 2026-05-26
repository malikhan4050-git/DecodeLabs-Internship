import string
import secrets

def get_password_length():
    while True:
        try:
            length = int(input("Enter password length: "))
            if length < 8:
                print("Password length must be at least 8 characters.")
                continue
            if length > 64:
                print("Password length cannot exceed 64 characters.")
                continue
            return length
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_user_preferences():
    print("\nPassword Options:")
    print("1. Basic (letters + digits only)")
    print("2. Enhanced (letters + digits + special characters)")
    print("3. Custom (choose what to include)")
    
    while True:
        choice = input("Enter your choice (1/2/3): ")
        if choice == '1':
            return {'special': False, 'force_number': False}
        elif choice == '2':
            return {'special': True, 'force_number': False}
        elif choice == '3':
            return get_custom_preferences()
        else:
            print("Invalid choice. Try again.")

def get_custom_preferences():
    include_special = input("Include special characters? (y/n): ").lower() == 'y'
    force_number = input("Force at least one number? (y/n): ").lower() == 'y'
    return {'special': include_special, 'force_number': force_number}

def build_character_pool(include_special):
    pool = string.ascii_letters + string.digits
    if include_special:
        pool += "!@#$%&*?"
    return pool

def generate_password(length, pool, force_number):
    if force_number:
        password_chars = [secrets.choice(pool) for _ in range(length - 1)]
        password_chars.append(secrets.choice(string.digits))
        secrets.SystemRandom().shuffle(password_chars)
        return ''.join(password_chars)
    else:
        password_chars = [secrets.choice(pool) for _ in range(length)]
        return ''.join(password_chars)

def calculate_entropy(length, pool_size):
    import math
    return length * math.log2(pool_size)

def main():
    print("=" * 45)
    print("RANDOM PASSWORD GENERATOR - TASK 1 & 2")
    print("=" * 45)
    
    length = get_password_length()
    prefs = get_user_preferences()
    
    pool = build_character_pool(prefs['special'])
    pool_size = len(pool)
    
    password = generate_password(length, pool, prefs['force_number'])
    entropy = calculate_entropy(length, pool_size)
    
    print("\n" + "-" * 45)
    print(f"Generated Password: {password}")
    print(f"Password Length: {length} characters")
    print(f"Character Pool Size: {pool_size}")
    print(f"Includes Special Chars: {prefs['special']}")
    print(f"Force At Least One Number: {prefs['force_number']}")
    print(f"Entropy: {entropy:.2f} bits")
    print("-" * 45)
    
    if entropy >= 80:
        print("Security Level: VERY STRONG")
    elif entropy >= 60:
        print("Security Level: STRONG")
    else:
        print("Security Level: MODERATE")
    
    print("=" * 45)

if __name__ == "__main__":
    main()