import sh_player

class Player(sh_player.Player):
    def __init__(self, username, uuid_, pos, net):
        super().__init__(username, uuid_, pos)
        self.net = net
