import logging

print("Three messages are logged: a warning, then basicConfig(DEBUG), then a debug message.", flush=True)
print("Only the first appears below (logging writes to stderr).", flush=True)

logging.warning("first call")                    # quietly sets up the root logger with the default level
logging.basicConfig(level=logging.DEBUG)         # ignored: the root logger already has a handler
logging.debug("this debug message never appears")
