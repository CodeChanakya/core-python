total_paise = 1000_00          # 1,000.00 rupees
people = 3
share = total_paise // people  # the same share for everyone
print("each pays", share, "paise")
print("together  ", share * people, "paise")
print("missing   ", total_paise - share * people, "paise")
