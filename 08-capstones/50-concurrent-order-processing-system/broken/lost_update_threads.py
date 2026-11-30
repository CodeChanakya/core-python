import threading

total = 0
both_have_read = threading.Barrier(2)               # makes the unlucky timing happen every time


def add_ten():
    global total
    seen = total                                    # read
    both_have_read.wait()                           # both threads have now read the same old value
    total = seen + 10                               # write: the second write overwrites the first


threads = [threading.Thread(target=add_ten) for _ in range(2)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print("two threads each added 10 to 0, and the total is", total, "<- one update was lost")
print("Read-add-write is three steps. Put it inside `with lock:` (see Stats in invoices.py).")
