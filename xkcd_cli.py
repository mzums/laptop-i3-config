### .config/xkcd_cli.py

import requests
from PIL import Image, ImageOps, ImageDraw, ImageFont
import os
from datetime import datetime
import subprocess
import re
from datetime import datetime


comic_url = "https://xkcd.com/info.0.json"
output_path = "/home/mzums/.config/latest_xkcd.png"
screen_width, screen_height = 1080, 1920


def get_comic():
    response = requests.get(comic_url)
    data = response.json()

    img_url = data['img']
    img_response = requests.get(img_url)

    if img_response.status_code == 200:
        with open("latest_xkcd.png", "wb") as img_file:
            img_file.write(img_response.content)
        print("Saved img as phase_change.png")
    else:
        print(f"Error while saving img: {img_response.status_code}")


def crop_img(width, height):
    crop_width = 5
    crop_height = 5
    cropped_img = inverted_img.crop((crop_width, crop_height, width - crop_width, height - crop_height))

    return cropped_img


def get_font(size):
    try:
        font = ImageFont.truetype("/usr/share/fonts/adobe-source-code-pro/SourceCodePro-Regular.otf", size)
    except IOError:
        print("Font error.")
        font = ImageFont.load_default()

    return font


def place_text(textt, font, x, y, r, g, b):
    draw = ImageDraw.Draw(background)
    bbox = draw.textbbox((0, 0), textt, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    text_x = (screen_width - text_width - 200) // x
    text_y = (screen_height - text_height + 200) // y

    draw.text((text_x, text_y), textt, font=font, fill=(r, g, b))
    

def get_mommy_output():
    mommy_output = subprocess.run(
            ["mommy"],
            text=True,
            capture_output=True,
            check=True
        ).stderr.strip()

    mommy_output = re.sub(r'\x1b\[[0-9;]*m', '', mommy_output)
    mommy_output = re.sub(r'~.*', '', mommy_output)
    return mommy_output


def place_img(img):
    img = Image.open(img)
    aspect_ratio = img.height / img.width
    img = img.resize((int(screen_width / 5), int(screen_width / 5 * aspect_ratio)))
    width, height = img.size
    background.paste(img, (int((screen_width - width) / 1.15),  int((screen_height - height) / 15)))


def resize_img(img):
    max_width = int(0.8 * screen_width)
    max_height = int(0.8 * screen_height)
    width, height = img.size

    print(screen_width, screen_height)
    print(width, height)

    if width > height:
        scale = max_width / width
        width *= scale
        height *= scale
    else:
        scale = max_height / height
        height *= scale
        width *= scale

    height = int(height)
    width = int(width)

    print(scale)
    print(width, height)

    resized_img = img.resize((width, height))

    return resized_img


if __name__ == "__main__":
    get_comic()

    img = Image.open("latest_xkcd.png")
    inverted_img = ImageOps.invert(img.convert("RGB"))

    width, height = inverted_img.size

    cropped_img = crop_img(width, height)

    img_resized = resize_img(cropped_img)
    #img_resized = cropped_img

    background = Image.new("RGB", (screen_width, screen_height), (0, 0, 0))

    background.paste(img_resized, (int((screen_width - img_resized.width) / 2), int((screen_height - img_resized.height) / 1.8)))

    draw = ImageDraw.Draw(background)

    mommy_output = get_mommy_output()
    place_text(f"{mommy_output} \u2764\uFE0F", get_font(20), 20, 5, 255, 20, 147)


    background.save("/home/mzums/.config/latest_xkcd2.png")
    os.system("feh --bg-center /home/mzums/.config/latest_xkcd2.png")
    