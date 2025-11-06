def info(dic):
    name = input("What is your name: ")
    bid = int(input("What is your bid: $"))
    dic[name] = bid

def silence_bid():
    bid = {}
    highest_bid = 0
    highest_bidder = ""
    other_players = True
    while other_players:
        info(bid)
        ask = input("Is there another bidder (Yes or No)?: ")
        if ask.lower() == "no":
            other_players = False
    for key,value in bid.items():
        if value > highest_bid:
            highest_bid = value
            highest_bidder = key
    print(f"The highest bidder is {highest_bidder} with a bid of ${highest_bid}")

silence_bid()
