def chance_of_heads(flips, heads, p):
    # flips: how many times the coin is flipped
    # heads: how many heads you want, exactly
    # p: the chance that one flip lands heads, e.g. 0.5 for a fair coin
    # return the chance of exactly that many heads
    if heads > flips:
        return 0
    
    # factorials
    factorials = [1]
    for n in range(1, flips + 1):
        factorials.append(factorials[n-1] * n)
    
    comb = factorials[flips] / (factorials[heads] * factorials[flips-heads])
    probab = (p ** heads) * ((1 - p) ** (flips - heads))

    return comb * probab
