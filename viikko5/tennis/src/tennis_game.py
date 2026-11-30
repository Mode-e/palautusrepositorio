class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.m_score1 = 0
        self.m_score2 = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.m_score1 = self.m_score1 + 1
        else:
            self.m_score2 = self.m_score2 + 1

    def draw(self):
        if self.m_score1 == 0:
            return "Love-All"
        if self.m_score1 == 1:
            return "Fifteen-All"
        if self.m_score1 == 2:
            return "Thirty-All"
        return "Deuce"

    def advantage(self, minus_result):
        if minus_result == 1:
            return "Advantage player1"
        return "Advantage player2"

    def win(self, minus_result):
        if minus_result >= 2:
            return "Win for player1"
        return "Win for player2"

    def scoreboard(self, score):
        names = {
            0: "Love",
            1: "Fifteen",
            2: "Thirty",
            3: "Forty",
        }
        return names[score]

    def get_score(self):
        if self.m_score1 == self.m_score2:
            return self.draw()

        if self.m_score1 >= 4 or self.m_score2 >= 4:
            minus_result = self.m_score1 - self.m_score2
            if abs(minus_result) == 1:
                return self.advantage(minus_result)
            return self.win(minus_result)

        return (
            f"{self.scoreboard(self.m_score1)}-{self.scoreboard(self.m_score2)}"
        )
