#otp_verification.py

import hashlib
import os


def function_F(hash_value):
    hash_as_int = int(hash_value, 16)
    otp_numeric = hash_as_int % 10000
    otp = str(otp_numeric).zfill(4)
    return otp


def load_hash_from_file(filename="otp_hash_storage.txt"):
    try:
        if not os.path.exists(filename):
            print(f"File '{filename}' not found.")
            return None

        with open(filename, 'r') as file:
            hash_value = file.read().strip()

        if not hash_value:
            print(f"File '{filename}' is empty.")
            return None

        print(f"Hash retrieved from file: {hash_value}")
        return hash_value

    except Exception as e:
        print(f"Failed to read hash from file: {e}")
        return None


def remove_hash_from_file(filename="otp_hash_storage.txt"):
    try:
        # Overwrite file with empty content
        with open(filename, 'w') as file:
            file.write("")
        print(f"[INFO] Hash removed from '{filename}' (OTP consumed)")
    except Exception as e:
        print(f"[ERROR] Failed to remove hash: {e}")


def verify_otp(user_otp):
    print("-"*60)
    print("OTP VERIFICATION SYSTEM")
    print("-"*60)

    # Input validation
    if not user_otp:
        print("OTP cannot be empty.")
        return False

    # Ensure OTP is 4 digits
    if len(user_otp) != 4 or not user_otp.isdigit():
        print("OTP must be exactly 4 digits.")
        return False

    # Step 1: Load stored hash H
    hash_H = load_hash_from_file()

    if hash_H is None:
        print("No hash found. Generate an OTP first.")
        return False

    # Step 2: Apply Function F to generate O' from H
    otp_prime = function_F(hash_H)
    print(f"Expected OTP (O'): {otp_prime}")
    print(f"User provided OTP (O): {user_otp}")

    # Step 3: Compare O with O'
    if user_otp == otp_prime:
        print("-"*60)
        print("OTP Verification SUCCESSFUL ✓")
        print("-"*60)

        # Step 4: Remove hash after successful verification
        remove_hash_from_file()
        return True
    else:
        print("-"*60)
        print("OTP Verification UNSUCCESSFUL ✗")
        print("-"*60)
        print("OTP does not match expected value.")
        return False


def verification():

    print("\n" + "-"*60)
    print("OTP VERIFICATION")
    print("-"*60)

    user_input = input("Enter your 4-digit OTP: ").strip()
    verify_otp(user_input)



if __name__ == "__main__":

    verification()
