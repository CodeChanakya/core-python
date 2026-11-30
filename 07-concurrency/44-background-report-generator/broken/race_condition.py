import threading


class Counter:
    def __init__(self, between):
        self.value = 0
        self.between = between

    def increment(self):
        current = self.value          # read
        self.between()                # another thread gets its turn here
        self.value = current + 1      # write back a stale number


barrier = threading.Barrier(2, timeout=10)      # makes both threads read before either one writes
counter = Counter(barrier.wait)
threads = [threading.Thread(target=counter.increment) for _ in range(2)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print("two increments, expected 2, got", counter.value)
print("Without the barrier this happens only now and then, which is what makes it so hard to find.")
