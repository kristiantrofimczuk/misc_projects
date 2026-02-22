import sh_net

# Like threading.Event, but over a connection
class NetEvent:
    netevent_count = 0

    netevents = []
    def __init__(self):
        assert NetEvent.netevent_count < 255

        self.id = NetEvent.netevent_count
        NetEvent.netevent_count += 1

        NetEvent.netevents.append(self)

sh_net.Net.add_channel("netevent_update")


def cb_netevent_update(net):
    _id = net.read_u8()
    val = net.read_bool()

    netevent = NetEvent.netevents[_id]

sh_net.Net.add_listener("netevent_update", cb_netevent_update)

