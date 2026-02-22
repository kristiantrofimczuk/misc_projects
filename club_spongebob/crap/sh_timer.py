import time
import threading

class Timer:
    def __init__(self, delay, repititions, callback):
        self.delay = delay
        self.repititions = repititions
        self.callback = callback


        self.thread = threading.Thread(target=Timer.loop, args=(self,))
        self.thread.daemon = True
        self.thread.start()

    @staticmethod
    def loop(timer):




