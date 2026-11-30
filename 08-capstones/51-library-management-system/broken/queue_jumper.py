available = 1
queue = ["Meera", "Asha"]                    # Meera has waited longest

def borrow_wrong(member):
    global available
    if available > 0:                        # only asks "is a copy free?", never "is it held for someone?"
        available -= 1
        return f"{member} borrows it"
    return f"{member} must wait"


print("one copy comes back; the queue is", queue)
print(borrow_wrong("Dev"), "<- a stranger took the copy held for Meera")
print("The rule is: free copies are held for the queue. Dev needs MORE free copies than people waiting.")
