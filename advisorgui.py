import tkinter as tk
from tkinter import messagebox
from positions import positions
from formations import formations
from tkinter import ttk
from gifs import objective_gifs,tactical_gifs,GifPlayer

GREEN = "#2E7D4F"
FRAME_BG = "#E6E3D6"
BORDER_FRAME = "#A8B5A0"
BG_COLOR ="#e8e5d8"
logo_ascii = """                                                                                                        
                                                                                                        
██████ ██▄  ▄██   ██████ ▄████▄ ▄█████ ██████ ██ ▄█████   ▄████▄ ████▄  ██  ██ ██ ▄█████ ▄████▄ █████▄  
██▄▄   ██ ▀▀ ██     ██   ██▄▄██ ██       ██   ██ ██       ██▄▄██ ██  ██ ██▄▄██ ██ ▀▀▀▄▄▄ ██  ██ ██▄▄██▄ 
██     ██    ██     ██   ██  ██ ▀█████   ██   ██ ▀█████   ██  ██ ████▀   ▀██▀  ██ █████▀ ▀████▀ ██   ██ 
                                                                                                        
"""

class AdvisorGui:

    def __init__(self,advisor):
        self.window = tk.Tk()
        self.window.configure(bg=GREEN,padx=20,pady=20)
        self.window.geometry("650x1200")
        logo = tk.Label(self.window,text=logo_ascii,bg=GREEN,font=("Courier", 7))
        logo.grid(row=0,column=0,columnspan=3)
        self.advisor = advisor
        self.tactical_frame()
        self.objective_frame()
        self.gif_frame(self.tactic_var.get(),self.obj_var.get())
        self.team_frame()
        self.suggestion_frame(self.tactic_var,self.obj_var,self.stars)

        self.window.mainloop()

    def tactical_frame(self):
        tactic_frame = tk.Frame(self.window,width=200,height=250,bg=FRAME_BG,bd=2,relief="flat",highlightbackground="#A8B5A0",highlightthickness=1,borderwidth=0)
        tactic_frame.grid_propagate(False)
        tactic_frame.grid(row=1, column=0, pady=10)

        tactic_label = tk.Label(tactic_frame,text="Tactical Choice",font=("Courier", 15),bg=FRAME_BG)
        tactic_label.grid(row=0,column=0)

        self.show_tactics_label = tk.Label(tactic_frame, text="* Choose a tactic *", wraplength=180, justify="left", bg=FRAME_BG)
        self.show_tactics_label.grid(row=6,column=0)

        self.tactic_var = tk.StringVar(value="")
        for row, (name, description) in enumerate(self.advisor.get_tactics()):
            tk.Radiobutton(
                tactic_frame,
                text=name,
                variable=self.tactic_var,
                value=name,
                command=lambda description = description: self.update_tactic(description),
                bg=BG_COLOR,
                selectcolor=BG_COLOR
            ).grid(row=row+1, column=0)
        tactic_frame.columnconfigure(0,weight=1)

    def objective_frame(self):
        objective_frame = tk.Frame(self.window,width=200,height=250,bg=FRAME_BG,bd=2,relief="flat",highlightbackground="#A8B5A0",highlightthickness=1,borderwidth=0)
        objective_frame.grid_propagate(False)
        objective_frame.grid(row=1, column=2, pady=10)

        objective_label = tk.Label(objective_frame, text="Objective Choice", font=("Courier", 15), bg=FRAME_BG)
        objective_label.grid(row=0, column=0)

        self.obj_var = tk.StringVar(value="")

        for row, obj in enumerate(self.advisor.get_objectives()):
            tk.Radiobutton(
                objective_frame,
                text=obj,
                variable=self.obj_var,
                value=obj,
                bg=BG_COLOR,
                selectcolor=BG_COLOR,
                command=self.update_objective_gif
            ).grid(row=row+1,column=0)


    def team_frame(self):
        team_frame = tk.Frame(self.window,width=600,height=130,bg=FRAME_BG,bd=2,relief="flat",highlightbackground="#A8B5A0",highlightthickness=1,borderwidth=0)
        team_frame.grid_propagate(False)
        team_frame.grid(row=2, column=0,columnspan=3,padx=10, pady=10)
        tactic_label = tk.Label(team_frame, text="Your team", font=("Courier", 15), bg=FRAME_BG)
        tactic_label.grid(row=0, column=0)

        def_star = tk.IntVar(value=0)
        mid_star = tk.IntVar(value=0)
        att_star = tk.IntVar(value=0)

        self.stars = [def_star,mid_star,att_star]
        team_sub = ["Defense","Midfield","Attack"]

        for e in range(len(team_sub)):
            def_label = tk.Label(team_frame, text=team_sub[e], font=("Courier", 10), bg=FRAME_BG)
            def_label.grid(row=e+1, column=0,padx=10)
            for star in range(1,6):
                tk.Radiobutton(
                    team_frame,
                    text="★"*star,font=("Courier",8),fg="#D4AF37",
                    variable=self.stars[e],
                    value=star,
                    bg=BG_COLOR,
                    selectcolor=BG_COLOR
                ).grid(row=e+1,column=star)

        position_frame = tk.Frame(team_frame, bg=FRAME_BG)
        position_frame.grid(row=4, column=0, columnspan=6, pady=5)

        tk.Label(
            position_frame,
            text="Position of your best player",
            bg=FRAME_BG
        ).grid(row=0, column=0)

        self.best_position = ttk.Combobox(
            position_frame,
            values=[
                "GK",
                "CB",
                "FB",
                "WB",
                "DM",
                "CM",
                "WM",
                "CAM",
                "Winger",
                "ST"
            ],
            state="readonly",
            width=12
        )
        self.best_position.grid(row=0, column=1, padx=5)



    def suggestion_frame(self,tactic,objective,stars):
        suggestion_frame = tk.Frame(self.window, width=600, height=200, bg=FRAME_BG, bd=2, relief="flat",
                              highlightbackground="#A8B5A0", highlightthickness=1, borderwidth=0)
        suggestion_frame.grid_propagate(False)
        suggestion_frame.grid(row=3,column=0,columnspan=3,padx=10, pady=10)
        for col in range(3):
            suggestion_frame.columnconfigure(col, weight=1, uniform="suggestion")
        tactic_label = tk.Label(suggestion_frame, text="Suggestion:", font=("Courier", 16), bg=FRAME_BG)
        tactic_label.grid(row=0, column=0)

        def button_command():
            self.sugg_button.grid_forget()

            stars_values = [star.get() for star in self.stars]
            objective_value = objective.get()
            tactic_value = tactic.get()

            tactic_advice = self.advisor.suggestion(
                tactic_value,
                objective_value,
                stars_values
            )

            formation_advice = self.advisor.formation_suggestion(
                self.best_position.get(),
                stars_values
            )
            self.text_advice = tk.Label(
                suggestion_frame,
                text=f"{tactic_advice}\nFormation: {formation_advice}",
                font=("Courier", 20, "bold"),
                wraplength=500,
                justify="center"
            )
            self.text_advice.grid(
                row=1,
                column=0,
                columnspan=3
            )
            self.field_frame(formation_advice)

        def reset():
            self.obj_var.set("")
            for star in self.stars:
                star.set(0)
            self.text_advice.grid_forget()
            self.sugg_button.grid(row=1,column=0,columnspan=3,sticky="nsew")


        self.sugg_button = tk.Button(suggestion_frame,text="Click for Tactical Advice",command=button_command)
        self.sugg_button.grid(row=1,column=0,columnspan=3,sticky="nsew")
        self.sugg_button.config(width=35,height=5)

        reset_button = tk.Button(suggestion_frame,text="Reset",command=reset,width=15,height=2)
        reset_button.grid(row=2,column=1)

        if tactic == "" or objective == "" or stars[0] == 0 or stars[1] == 0 or stars[2] ==0:
            messagebox.showerror(message="Fill all the field first")
            return

    def field_frame(self, formation):
        field_frame = tk.Frame(
            self.window,
            width=600,
            height=200,
            bg=FRAME_BG,
            bd=2,
            relief="flat",
            highlightbackground="#A8B5A0",
            highlightthickness=1,
            borderwidth=0
        )

        field_frame.grid_propagate(False)
        field_frame.grid(
            row=4,
            column=0,
            columnspan=3,
            padx=10,
            pady=10
        )

        self.field_image = tk.PhotoImage(
            file="assets/soccer_field.png"
        )

        canvas = tk.Canvas(
            field_frame,
            width=600,
            height=200,
            highlightthickness=0
        )

        canvas.grid(row=0, column=0)

        canvas.create_image(
            0,
            0,
            image=self.field_image,
            anchor="nw"
        )

        size = 20

        for position in formations[formation]["positions"]:
            x, y = positions[position]

            canvas.create_oval(
                x, y,
                x + size,
                y + size,
                fill="blue"
            )

    def update_tactic_gif(self):
        tactic = self.tactic_var.get()
        self.tactic_gif.change_gif(
            tactical_gifs[tactic]
        )



    def update_tactic(self, description):
        self.show_tactics_label.config(
            text=f"{self.tactic_var.get()} : {description}"
        )

        self.update_tactic_gif()

    def update_objective_gif(self):
        objective = self.obj_var.get()
        gif2 = objective_gifs[objective]
        self.objective_gif.change_gif(gif2)

    def gif_frame(self,tactic,objective):
        gif_frame = tk.Frame(self.window,width=200,height=250,bg=FRAME_BG,bd=2,relief="flat",highlightbackground="#A8B5A0",highlightthickness=1,borderwidth=0)
        gif_frame.grid_propagate(False)
        gif_frame.grid(row=1, column=1, pady=10,padx=10)


        gif = tactical_gifs[tactic]

        gif2 = objective_gifs[objective]

        self.tactic_gif = GifPlayer(
            gif_frame,
            gif,
            row=0
        )

        self.objective_gif = GifPlayer(
            gif_frame,
            gif2,
            row=1
        )