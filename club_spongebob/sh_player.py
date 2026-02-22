from dataclasses import dataclass
import time

import sh_util

@dataclass
class Moving:
    start_time: float
    from_pos: (float, float)
    to_pos: (float, float)

@dataclass
class Still: pass

PlayerState = Moving | Still

class Player:
    players = []

    def __init__(self, username, _uuid, pos):
        self.username = username
        self.uuid = _uuid
        self.pos = pos

        self.state = Still()

        Player.players.append(self)

    def update_pos(self):
        match self.state:
            case Still():
                pass
            case Moving(start_time, from_pos, to_pos):
                elapsed = time.time() - start_time

                if elapsed >= 1:
                    self.pos = to_pos
                    self.state = Still()
                else:
                    self.pos = sh_util.lerp_point(from_pos, to_pos, elapsed)

    @staticmethod
    def find_by_username(username):
        for ply in Player.players:
            if ply.username == username: return ply

    @staticmethod
    def find_by_uuid(_uuid):
        for ply in Player.players:
            if ply.uuid == _uuid: return ply

    def __repr__(self):
        # TODO: movement state
        return f"Player({self.username}, {self.uuid}, {self.pos})"
