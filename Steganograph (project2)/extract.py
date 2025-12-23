from PIL import Image

def binary_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join(chr(int(char, 2)) for char in chars)

def extract_message(image_path):
    img = Image.open(image_path)
    pixels = img.load()

    binary_data = ""

    for y in range(img.height):
        for x in range(img.width):
            r, g, b = pixels[x, y]
            binary_data += str(r & 1)

            if binary_data.endswith("1111111111111110"):
                binary_data = binary_data[:-16]
                message = binary_to_text(binary_data)
                print("🔓 Hidden Message:")
                print(message)
                return

    print("❌ No hidden message found")

extract_message("output.png")
