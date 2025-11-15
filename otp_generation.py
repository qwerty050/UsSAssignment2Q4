#otp_generation.py

import hashlib
from datetime import datetime
import os

def generate_hash_from_timestamp():
    #Generates a SHA-256 hash from the current system date and time.

    # Get current date and time with microsecond precision
    # Format: YYYY-MM-DD HH:MM:SS.microseconds
    current_datetime = datetime.now()
    datetime_string = current_datetime.strftime("%Y-%m-%d %H:%M:%S.%f")

    print(f"Current DateTime: {datetime_string}")

    # Convert string to bytes (required for hashing)
    datetime_bytes = datetime_string.encode('utf-8')

    # Generate SHA-256 hash
    hash_object = hashlib.sha256(datetime_bytes)

    # Get hexadecimal representation of hash
    hash_hex = hash_object.hexdigest()

    print(f" Generated Hash (H): {hash_hex}")

    return hash_hex


def function_F(hash_value):

    #Function F: Extracts a 4-digit numeric OTP from a SHA-256 hash.

    #Algorithm:
    #1. Convert hexadecimal hash to decimal integer
    #2. Use modulo operation to ensure 4-digit range (0000-9999)
    #3. Format as zero-padded 4-digit string


    # Convert hex hash to integer
    # This creates a large integer from the hash
    hash_as_int = int(hash_value, 16)

    # Apply modulo 10000 to get value in range [0, 9999]
    otp_numeric = hash_as_int % 10000

    # Format as 4-digit string with leading zeros
    otp = str(otp_numeric).zfill(4)

    return otp


def store_hash_in_file(hash_value, filename="otp_hash_storage.txt"):
    #store the generated hash in a text file for later verification.
    try:
        # Write hash to file (overwrites existing content)
        with open(filename, 'w') as file:
            file.write(hash_value)
        print(f"Hash stored in '{filename}'")
    except Exception as e:
        print(f"Failed to store hash: {e}")


def generate_otp():
   #function to manage OTP generation process.
    print("-"*60)
    print("OTP GENERATION SYSTEM")
    print("-"*60)

    # Step 1: Generate hash H from current timestamp
    hash_H = generate_hash_from_timestamp()

    # Step 2: Apply Function F to extract OTP
    otp_O = function_F(hash_H)

    # Step 3: Store hash H in file
    store_hash_in_file(hash_H)

    # Step 4: Display OTP to user
    print("-"*60)
    print(f"Your OTP is: {otp_O}")
    print("-"*60)
    print("This OTP should be sent to the user securely.")
    print("The hash has been stored for verification.")

    return otp_O, hash_H


if __name__ == "__main__":
    generate_otp()
