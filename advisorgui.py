import tkinter as tk
from tkinter import messagebox

import advisor
from advisor import Advisor
from tactics import tactics_weight

GREEN = "#2E7D4F"
FRAME_BG = "#E6E3D6"
BORDER_FRAME = "#A8B5A0"
BG_COLOR ="#e8e5d8",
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
        self.team_frame()
        self.field_frame()
        self.suggestion_frame(self.tactic_var,self.obj_var,self.stars)

        self.window.mainloop()

    def tactical_frame(self):
        tactic_frame = tk.Frame(self.window,width=200,height=250,bg=FRAME_BG,bd=2,relief="flat",highlightbackground="#A8B5A0",highlightthickness=1,borderwidth=0)
        tactic_frame.grid_propagate(False)
        tactic_frame.grid(row=1, column=0, pady=10)

        tactic_label = tk.Label(tactic_frame,text="Tactical Choice",font=("Courier", 15),bg=FRAME_BG)
        tactic_label.grid(row=0,column=0)

        show_tactics_label = tk.Label(tactic_frame, text="* Choose a tactic *", wraplength=180, justify="left", bg=FRAME_BG)
        show_tactics_label.grid(row=6,column=0)

        self.tactic_var = tk.StringVar(value="")
        for row, (name, description) in enumerate(self.advisor.get_tactics()):
            tk.Radiobutton(
                tactic_frame,
                text=name,
                variable=self.tactic_var,
                value=name,
                command=lambda description = description: show_tactics_label.config(text=f"{self.tactic_var.get()} : {description}"),
                bg=BG_COLOR,
                selectcolor=BG_COLOR
            ).grid(row=row+1, column=0)
        tactic_frame.columnconfigure(0,weight=1)

    def objective_frame(self):
        objective_frame = tk.Frame(self.window,width=200,height=250,bg=FRAME_BG,bd=2,relief="flat",highlightbackground="#A8B5A0",highlightthickness=1,borderwidth=0)
        objective_frame.grid_propagate(False)
        objective_frame.grid(row=1, column=2,padx=10, pady=10)

        tactic_label = tk.Label(objective_frame, text="Objective Choice", font=("Courier", 15), bg=FRAME_BG)
        tactic_label.grid(row=0, column=0)

        self.obj_var = tk.StringVar(value="")

        for row, obj in enumerate(self.advisor.get_objectives()):
            tk.Radiobutton(
                objective_frame,
                text=obj,
                variable=self.obj_var,
                value=obj,
                bg=BG_COLOR,
                selectcolor=BG_COLOR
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
            self.text_advice = tk.Label(suggestion_frame,text=self.advisor.suggestion(tactic,objective.get(),stars = [star.get() for star in self.stars]),
                                        font=("Courier",20,"bold"),wraplength=500,justify="center")
            self.text_advice.grid(row=1,column=0,columnspan=3)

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
            tk.messagebox.showerror(message="Fill all the field first")
            return

    def field_frame(self):
        field_frame = tk.Frame(self.window, width=600, height=200, bg=FRAME_BG, bd=2, relief="flat",
                              highlightbackground="#A8B5A0", highlightthickness=1, borderwidth=0)
        field_frame.grid_propagate(False)
        field_frame.grid(row=4, column=0, columnspan=3, padx=10, pady=10)
        self.field_image = tk.PhotoImage(file="assets/soccer_field.png")

        canvas = tk.Canvas(field_frame, width=600, height=200, highlightthickness=0)
        canvas.grid(row=0, column=0)
        canvas.create_image(0,0,image=self.field_image,anchor="nw")

        tamanho = 20

        canvas.create_oval( #gk
            10, 90, 10+tamanho, 90+tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval( #cb_center
            60, 90, 60+tamanho, 90+tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval( #cb_left
            80, 60, 80+tamanho, 60+tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval( #cb_right
            80, 120, 80+tamanho, 120+tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # fb_right
            80, 170, 80+tamanho, 170+tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # fb_left
            80, 10, 80+tamanho, 10+tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # dm_center
            160, 90, 160 + tamanho, 90 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # dm_right
            180, 120, 180 + tamanho, 120 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # dm_left
            180, 60, 180 + tamanho, 60 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # wb_left
            180, 10, 180 + tamanho, 10 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # wb_right
            180, 170, 180 + tamanho, 170 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # cm_right
            300, 120, 300 + tamanho, 120 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # cm_left
            300, 60, 300 + tamanho, 60 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # wm_left
            300, 10, 300 + tamanho, 10 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # wm_right
            300, 170, 300 + tamanho, 170 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # cam_center
            420, 90, 420 + tamanho, 90 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # cam_right
            450, 120, 450 + tamanho, 120 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # cam_left
            450, 60, 450 + tamanho, 60 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # st_center
            530, 90, 530 + tamanho, 90 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # st_right
            550, 120, 550 + tamanho, 120 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # st_left
            550, 60, 550 + tamanho, 60 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # w_left
            500, 10, 500 + tamanho, 10 + tamanho,
            fill="blue",
            outline=""
        )
        canvas.create_oval(  # w_right
            500, 170, 500 + tamanho, 170 + tamanho,
            fill="blue",
            outline=""
        )