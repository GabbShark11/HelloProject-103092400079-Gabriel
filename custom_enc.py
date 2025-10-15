import re

from PIL import Image

WIDTH, HEIGHT = 1080, 1080
img = Image.new("RGB", (WIDTH, HEIGHT), color=(0, 0, 0))
pixels = img.load()

with open("printer_log.txt") as f:
    for line in f:
        match = re.search(r"tx=(\d+), ty=(\d+).*packet: ([\d.]+)", line)
        if match:
            x, y = int(match.group(1)), int(match.group(2))
            packet = match.group(3).split('.')
            if len(packet) == 3:
                r, g, b = map(int, packet)
                if x < WIDTH and y < HEIGHT:
                    pixels[x, y] = (r, g, b)

img.save("output1.png")
