
from cryptography.fernet import Fernet

# Step 1: Generate a key for encryption and decryption
key = Fernet.generate_key()
cipher = Fernet(key)

# Step 2: Take input from user
data = input("Enter text to encrypt: ").encode()

# Step 3: Encrypt the data
encrypted_data = cipher.encrypt(data)
print("\n🔐 Encrypted text:", encrypted_data.decode())

# Step 4: Decrypt the data
decrypted_data = cipher.decrypt(encrypted_data)
print("🔓 Decrypted text:", decrypted_data.decode())

# Step 5: Display the key
print("\nKeep this secret key safe if you want to decrypt later:")
print(key.decode())
