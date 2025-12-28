import tkinter as tk


root = tk.Tk()
root.title("Chess Game")

BOARD_SIZE = 8
SQUARE_SIZE = 80

canvas = tk.Canvas(root, width=640, height=640)
canvas.pack()



def draw_board():
    canvas.delete("all")

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            color = "bisque" if (row + col) % 2 == 0 else "sienna"

            x1 = col * SQUARE_SIZE
            y1 = row * SQUARE_SIZE
            x2 = x1 + SQUARE_SIZE
            y2 = y1 + SQUARE_SIZE

            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline=""
            )

pieces = {
    "r": "♜", "n": "♞", "b": "♝", "q": "♛", "k": "♚", "p": "♟",
    "R": "♖", "N": "♘", "B": "♗", "Q": "♕", "K": "♔", "P": "♙"
}

board_state = [
    ["r","n","b","q","k","b","n","r"],
    ["p","p","p","p","p","p","p","p"],
    [" "," "," "," "," "," "," "," "],
    [" "," "," "," "," "," "," "," "],
    [" "," "," "," "," "," "," "," "],
    [" "," "," "," "," "," "," "," "],
    ["P","P","P","P","P","P","P","P",],
    ["R","N","B","Q","K","B","N","R"]
]

def draw_pieces():
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            piece = board_state[row][col]
            if piece != " ":
                x = col * SQUARE_SIZE + SQUARE_SIZE // 2
                y = row * SQUARE_SIZE + SQUARE_SIZE // 2

                
                piece_color = "black" if piece.isupper() else "white"

                canvas.create_text(
                    x, y,
                    text=pieces[piece],
                    font=("Arial", 36),
                    fill=piece_color
                )
   
                
draw_board()
draw_pieces()

root.mainloop()