from PIL import Image

# Open the image
image = Image.open("ship.png")

# Save as BMP
image.save("ship.bmp", "BMP")