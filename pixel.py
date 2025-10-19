from PIL import Image

def encrypt_image(image_path, key, output_path):
    """Encrypts the image using XOR operation with the given key."""
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size
    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            # XOR each color channel with key
            pixels[x, y] = (r ^ key, g ^ key, b ^ key)
    
    img.save(output_path)
    print(f"Image encrypted successfully! Saved as {output_path}")


def decrypt_image(image_path, key, output_path):
    """Decrypts the image using XOR operation with the same key."""
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size
    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]
            # XOR again to get original pixel values
            pixels[x, y] = (r ^ key, g ^ key, b ^ key)
    
    img.save(output_path)
    print(f"Image decrypted successfully! Saved as {output_path}")


print("=== Simple Image Encryption Tool ===")
choice = input("Do you want to encrypt or decrypt an image? (e/d): ").lower()
image_path = input("Enter image file path (e.g., image.jpg): ")
key = int(input("Enter encryption key (0-255): "))
if choice == 'e':
    output_path = "encrypted_image.png"
    encrypt_image(image_path, key, output_path)
elif choice == 'd':
    output_path = "decrypted_image.png"
    decrypt_image(image_path, key, output_path)
else:
    print("Invalid choice! Please select 'e' or 'd'.")
