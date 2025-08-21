from PIL import Image

image = Image.open('ship.bmp')
new_ship = image.resize((79,63),Image.LANCZOS)
new_ship.save('images/new_ship.bmp')
