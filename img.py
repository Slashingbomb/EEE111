import time
from PIL import Image

def play():

    img = Image.open("coco-martin-sir-tapos-na-po.jpg")
    img.show()
    # lyrics = [
    #     "ser, tapos na po"
    # ]

    # # karaoke-style printing
    # for line in lyrics:
    #     for word in line.split():
    #         print(word, end=" ", flush=True)
    #         time.sleep(0.7)  # delay between words
    #     print()  # move to next line
    #     time.sleep(1.2)  # delay between lines