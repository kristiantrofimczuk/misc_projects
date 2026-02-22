import time
import threading

class Timer:
    timers = []

    def __init__(self, delay, repititions, callback):
        self.delay = delay
        self.repititions = repititions
        self.callback = callback

        self.last_repitition = time.time()
        self.repititions_completed = 0

        Timer.timers.append(self)

    def stop(self):
        # TODO: Lock
        ind = Timer.timers.index(self)

        del Timer.timers[ind]

    @staticmethod
    def simple(delay, callback):
        return Timer(delay, 1, callback)

    @staticmethod
    def loop():
        while True:
            for i, timer in enumerate(Timer.timers):
                if timer.repititions_completed == timer.repititions:
                    del Timer.timers[i]
                    continue

                if time.time() - timer.last_repitition >= timer.delay:
                    timer.callback()
                    timer.repititions_completed += 1




Timer.thread = threading.Thread(target=Timer.loop)
Timer.thread.daemon = True
Timer.thread.start()



