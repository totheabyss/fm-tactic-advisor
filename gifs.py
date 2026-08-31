from PIL import Image, ImageTk
import tkinter as tk


class GifPlayer:
    def __init__(self, parent, path, row, column=0):
        self.parent = parent
        self.row = row
        self.column = column
        self.after_id = None

        self.gif_label = tk.Label(parent)
        self.gif_label.grid(row=row,column=column,pady=5)

        self.change_gif(path)

    def change_gif(self, path):
        gif = Image.open(path)
        if self.after_id:
            self.parent.after_cancel(self.after_id)

        self.frames = []

        for frame in range(gif.n_frames):
            gif.seek(frame)
            frame_image = ImageTk.PhotoImage(gif.copy())
            self.frames.append(frame_image)

        self.animate()

    def animate(self, frame=0):
        self.gif_label.config(image=self.frames[frame])

        frame = (frame + 1) % len(self.frames)

        self.after_id = self.parent.after(
            100,
            self.animate,
            frame
        )


tactical_gifs = {
    "":"assets/tactics_placeholder.png",
    "Possession": "assets/Possession.gif",
    "GegenPress": "assets/GegenPress.gif",
    "Counter Attack": "assets/Counter_Attack.gif",
    "Catenaccio": "assets/Catenaccio.gif"
}

objective_gifs = {
    "":"assets/objective_placeholder.png",
    "Avoid Relegation": "assets/Avoid_Relegation.gif",
    "Mid Table": "assets/Mid_Table.gif",
    "European Places": "assets/European_Places.gif",
    "Title Fight": "assets/Title_Fight.gif"
}