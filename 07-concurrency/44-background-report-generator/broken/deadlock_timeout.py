import threading

lock_a, lock_b = threading.Lock(), threading.Lock()
both_hold_one = threading.Barrier(2, timeout=10)
both_have_tried = threading.Barrier(2, timeout=10)
report = []


def worker(name, first, second, second_name):
    with first:
        both_hold_one.wait()                           # make sure each thread holds its first lock
        if second.acquire(timeout=0.3):                # a real deadlock would wait forever; we give up after 0.3s
            second.release()
            report.append(f"{name} got both locks")
        else:
            report.append(f"{name} could not get {second_name}: deadlock")
        both_have_tried.wait()                         # keep holding the first lock until both have tried


threads = [threading.Thread(target=worker, args=("thread 1", lock_a, lock_b, "lock_b")),
           threading.Thread(target=worker, args=("thread 2", lock_b, lock_a, "lock_a"))]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
for line in sorted(report):
    print(line)
print("Each one holds what the other needs. The fix: every thread takes the locks in the same order.")
