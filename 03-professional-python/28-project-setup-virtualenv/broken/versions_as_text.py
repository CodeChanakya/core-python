installed = "1.9"
required = "1.10"
if installed >= required:
    print("Installed", installed, "is new enough for", required)
else:
    print("Installed", installed, "is too old for", required)
