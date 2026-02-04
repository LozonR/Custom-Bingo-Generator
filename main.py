from random import choice
from PIL import Image, ImageDraw, ImageFont

from phrases import PHRASES


class generate_bingo:
    def __init__(self, phrases: dict[str], rows: int, columns: int, cell_size: int, margin: int):
        self.phrases = phrases
        self.rows = rows
        self.columns = columns
        self.cell_size = cell_size
        self.margin = margin
        self.image_width = cell_size*columns + 2*margin
        self.image_height = cell_size*rows + 2*margin
        self.card = [[None for j in range(self.columns)] for i in range(self.rows)]

    def print_phrases(self):
        for phrase in self.phrases:
            print(phrase)


    def generate(self):

        for i in range(self.rows):
            for j in range(self.columns):
                if i == 2 and j == 2:
                    self.card[i][j] = ("", 1)
                    continue
                choice_phrase = choice(list(self.phrases.keys()))
                print(choice_phrase)
                self.card[i][j] = (choice_phrase, self.phrases.get(choice_phrase))

        print(self.card)
        
    def draw(self, file_name: str, background_file: str, font_file_name: str):
        bg = Image.open(background_file).convert("RGBA")
        draw = ImageDraw.Draw(bg)


        for row in range(self.rows):
            for col in range(self.columns):
                x = (self.margin + self.cell_size) * col + (self.margin // 2)
                y = (self.margin + self.cell_size) * row + (self.margin // 2)

                # Draw value
                value = str(self.card[row][col][0])
                font = ImageFont.truetype(font_file_name, (self.cell_size // 7) * self.card[row][col][1])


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
    board = generate_bingo(PHRASES, 5, 5, 140, 8)
    board.generate()
    board.draw("bingo.png", "background.png", "FiraCodeNerdFontMono-Bold.ttf")
