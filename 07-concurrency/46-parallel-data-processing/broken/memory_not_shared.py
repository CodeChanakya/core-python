import multiprocessing
from concurrent.futures import ProcessPoolExecutor

results = []                      # a global list


def add_to_results(item):
    results.append(item)          # changes the CHILD's copy of the list
    return len(results)


def main():
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=1, mp_context=context) as pool:
        print("inside the child, the list grows:", [pool.submit(add_to_results, x).result() for x in "abc"])
    print("in the parent, the list is still :", results)
    print("Each process has its own memory. Send results back with return, a Queue or a shared Value.")


if __name__ == "__main__":
    main()
