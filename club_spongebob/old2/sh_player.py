from dataclasses import dataclass


@dataclass
class PlayerMoving:
    time_moved: float
    from_pos: (float, float)
    to_pos: (float, float)

@dataclass
class PlayerStationary:
    pass

PlayerState = PlayerStationary | PlayerMoving

class Player:
    players = []
    def __init__(self, username, pos):
        self.username = username
        self.pos = pos

        self.state = PlayerStationary()

        Player.players.append(self)

    @staticmethod
    def find_by_username(username):
        for ply in Player.players:
            if ply.username == username:
                return ply

