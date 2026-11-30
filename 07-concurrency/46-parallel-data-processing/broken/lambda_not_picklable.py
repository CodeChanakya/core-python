import pickle
from concurrent.futures import ProcessPoolExecutor
import multiprocessing


def double(n):
    return n * 2


def main():
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=1, mp_context=context) as pool:
        print("a named function  :", list(pool.map(double, [1, 2, 3])))
        try:
            list(pool.map(lambda n: n * 2, [1, 2, 3]))
        except (pickle.PicklingError, AttributeError):
            print("a lambda          : could not be pickled, so it could not be sent to the child")


if __name__ == "__main__":
    main()
