import sh_net
import sh_logging


class Net(sh_net.Net):
    sockets = []
    def __init__(self, socket, side):
        super().__init__(socket, side)

        Net.sockets.append(socket)

    @staticmethod
    def broadcast(channel, net_data):
        sh_logging.log(f"[SERVER BROADCAST] <{channel}>: {net_data.data_to_send}")

        channel_id = Net.network_channel_ids[channel]
        for sock in Net.sockets:
            sock.sendall(channel_id.to_bytes() + net_data.data_to_send)

        net_data.data_to_send = b""
