from random import choice
from PIL import Image, ImageDraw, ImageFont
from copy import deepcopy
from sys import argv

from phrases import PHRASES


class generate_bingo:
    def __init__(self, phrases: dict[str], rows: int, columns: int, cell_size: int, hmargin: int, vmargin: int):
        self.phrases = phrases
        self.rows = rows
        self.columns = columns
        self.cell_size = cell_size
        self.margin = (hmargin, vmargin)
        self.image_width = cell_size*columns + 2*hmargin
        self.image_height = cell_size*rows + 2*vmargin
        self.card = [[None for j in range(self.columns)] for i in range(self.rows)]

    def print_phrases(self):
        for phrase in self.phrases.keys():
            print(phrase)


    def generate(self):

        phrases_temp = deepcopy(self.phrases)

        for i in range(self.rows):
            for j in range(self.columns):
                if i == 2 and j == 2:
                    self.card[i][j] = ("", 1)
                    continue
                if not phrases_temp:
                    self.card[i][j] = ("", 1)
                    continue
                    
                choice_phrase = choice(list(phrases_temp.keys()))
                self.card[i][j] = (choice_phrase, phrases_temp.get(choice_phrase))
                phrases_temp.pop(choice_phrase)

       
    def draw(self, file_name: str, background_file: str, font_file_name: str):
        bg = Image.open(background_file).convert("RGBA")
        draw = ImageDraw.Draw(bg)

        for row in range(self.rows):
            for col in range(self.columns):
                x = (self.margin[0] + self.cell_size) * col + 80
                y = (self.margin[1] + self.cell_size) * row + 385

                # Draw value
                value = str(self.card[row][col][0])
                font = ImageFont.truetype(font_file_name, (self.cell_size // 8) * self.card[row][col][1])

                draw.text(
                    (x + self.cell_size // 2, y + self.cell_size // 2),
                    value,
                    align="center",
                    anchor="mm",
                    font=font,
                    fill="black"
                )

        bg.save(file_name)
        print(f"Saved {file_name}")
       

if __name__ == "__main__":
    for i in range(int(argv[1])):
        board = generate_bingo(PHRASES, 5, 5, 209, 42, 31)
        board.generate()
        board.draw("output/bingo_{:03d}.png".format(i + 1), "background.png", "FiraCodeNerdFontMono-Bold.ttf")
