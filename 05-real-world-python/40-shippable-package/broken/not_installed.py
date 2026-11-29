try:
    import wordtools
except ModuleNotFoundError as error:
    print("ModuleNotFoundError:", error)
    print("Python searched every folder on sys.path and the package is in none of them.")
    print("The fix is to install it (pip install .) or to put its folder on sys.path.")
