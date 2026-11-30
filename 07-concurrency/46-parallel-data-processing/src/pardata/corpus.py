"""A made-up corpus. It is built with a tiny hand-written generator, so it is identical on every machine and version."""
VOCABULARY = ["the", "of", "and", "to", "in", "data", "report", "system", "process", "memory", "queue", "thread", "core",
              "task", "result", "chunk", "worker", "cache", "disk", "network", "batch", "stream", "index", "sort", "merge",
              "split", "count", "total", "value", "key", "line", "word", "file", "page", "row", "table", "field", "record",
              "binary", "signal", "lock", "event", "timer", "buffer", "socket", "kernel", "shell", "script", "module", "package"]


def make_corpus(documents, words_per_document, seed=1):
    """`documents` strings of `words_per_document` words each. Low-numbered words are much more common."""
    state = seed
    corpus = []
    for _ in range(documents):
        words = []
        for _ in range(words_per_document):
            state = (state * 1103515245 + 12345) % 2147483648
            index = (state >> 8) % len(VOCABULARY)
            words.append(VOCABULARY[index * index // len(VOCABULARY)])
        corpus.append(" ".join(words))
    return corpus
