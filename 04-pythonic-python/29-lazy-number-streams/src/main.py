"""Streams used one at a time, then chained into a pipeline."""
import streams as s


def main():
    print("A hand-written iterator:", list(s.Countdown(5)))
    print("The same as a generator:", list(s.countdown(5)))
    gen = s.countdown(3)
    print("A generator is not a list:", type(gen).__name__)
    print("next() asks for one value:", next(gen), next(gen), next(gen))
    try:
        next(gen)
    except StopIteration:
        print("a fourth next() raises StopIteration: the stream is finished")
    print()

    print("Endless streams, taken a few at a time")
    print("   count_from(10, 5):", s.take(5, s.count_from(10, 5)))
    print("   fibonacci()      :", s.take(12, s.fibonacci()))
    print("   primes()         :", s.take(10, s.primes()))
    print()

    print("A pipeline: naturals -> squares -> odd ones -> first five")
    pipeline = s.only(lambda n: n % 2 == 1, s.squares(s.count_from(1)))
    print("   ", s.take(5, pipeline))
    print("   running totals of 1 to 6:", list(s.running_total(range(1, 7))))
    print("   chunks of 3 from 1 to 8 :", list(s.chunks(range(1, 9), 3)))
    print("   flatten                 :", list(s.flatten([[1, 2], [3], [], [4, 5]])))
    print()

    print("Laziness: values are produced only when asked for")
    log = []
    stream = s.noisy(s.count_from(1), log)
    print("   created the stream; log so far:", log)
    print("   take(3):", s.take(3, stream), "| log:", log)
    print()

    print("A stream can be used only once")
    squares_stream = s.squares(range(1, 4))
    print("   first pass :", list(squares_stream))
    print("   second pass:", list(squares_stream))
    print("   A list can be used again:", [n * n for n in range(1, 4)] == [1, 4, 9])
    print()

    print("send(): a generator that receives values")
    average = s.moving_average()
    next(average)                                   # runs to the first yield
    print("   ", [average.send(v) for v in (10, 20, 60)])


if __name__ == "__main__":
    main()
