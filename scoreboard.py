from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score=0
        self.r_score=0
        self.update_scoreboard()


    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 200)
        self.write(self.l_score,align="center",font=("courier",80,"normal"))
        self.goto(100,200)
        self.write(self.r_score,align="center",font=("courier",80,"normal"))

        self.goto(0,250)

    def l_point(self):
        self.l_score+=1
        self.update_scoreboard()


    def r_point(self):
        self.r_score +=1
        self.update_scoreboard()

    def game_winner(self, winner):
        self.goto(0, 0)
        self.write(f"{winner} Wins!", align="center", font=("courier", 50, "bold"))

    def game_winner_animated(self, winner):
        message = f"{winner} Wins!"

        # Fade from black → white
        for opacity in range(0, 11):
            self.clear()
            self.goto(0, 0)
            self.color(opacity / 10, opacity / 10, opacity / 10)
            self.write(message, align="center", font=("courier", 50, "bold"))