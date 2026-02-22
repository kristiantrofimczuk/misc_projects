import sh_player

class Player(sh_player.Player):
    def __init__(self, username, pos, net):
        super().__init__(username, pos)
        self.net = net
