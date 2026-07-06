from PIL import Image

# Open the image
image = Image.open("image.webp")

# Crop coordinates
# (left, upper, right, lower)
crop_box = (100, 100, 400, 400)

# Crop image
cropped_image = image.crop(crop_box)

# Save image
cropped_image.save("cropped_image.jpg")

# Display image
cropped_image.show()

print("Image cropped successfully!")