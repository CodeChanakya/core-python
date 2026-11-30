managers = {"meera": None, "dev": "meera", "asha": "dev"}
managers["meera"] = "asha"                          # nothing stops the CEO from reporting to Asha


def chain_of_command(name, limit=6):
    chain = []
    while name is not None and len(chain) < limit:
        chain.append(name)
        name = managers[name]
    return chain


print("chain from Asha upwards (stopped after 6 steps):", chain_of_command("asha"))
print("Without a check, any loop through the tree makes 'walk up to the top' run forever.")
