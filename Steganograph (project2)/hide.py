from PIL import Image

def text_to_binary(text):
    return ''.join(format(ord(char), '08b') for char in text)

def hide_message(image_path, secret_message, output_path):
    img = Image.open(image_path)
    img = img.convert("RGB")
    pixels = img.load()

    binary_message = text_to_binary(secret_message) + "1111111111111110"
    data_index = 0

    for y in range(img.height):
        for x in range(img.width):
            if data_index < len(binary_message):
                r, g, b = pixels[x, y]
                r = (r & ~1) | int(binary_message[data_index])
                data_index += 1
                pixels[x, y] = (r, g, b)

    img.save(output_path)
    print("✅ Message hidden successfully!")

image_path = "input.png"
secret_message = "This is a secret message"
output_path = "output.png"

hide_message(image_path, secret_message, output_path)
