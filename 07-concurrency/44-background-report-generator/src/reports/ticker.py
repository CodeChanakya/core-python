"""A background loop that runs a function again and again until it is told to stop."""
import threading


class Ticker:
    def __init__(self, interval, func):
        if interval < 0:
            raise ValueError("interval cannot be negative")
        self.interval = interval
        self.func = func
        self.ticks = 0
        self.error = None
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, name="ticker", daemon=True)
        self._started = False

    def start(self):
        self._started = True
        self._thread.start()
        return self

    def _run(self):
        while not self._stop.is_set():
            try:
                self.func()
            except Exception as error:               # remember it: nobody is watching this thread
                self.error = error
                return
            self.ticks += 1
            if self._stop.wait(self.interval):        # sleeps, but wakes at once if stop() is called
                return

    def stop(self, timeout=5):
        """Ask the loop to finish, and wait for it. Safe to call twice, or before start()."""
        self._stop.set()
        if self._started:
            self._thread.join(timeout)

    def __enter__(self):
        return self.start()

    def __exit__(self, *exc_info):
        self.stop()
