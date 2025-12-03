import random

MAX_WORDS = 100

base = input("user_").strip()

symbols = ["!", "?", "_", "-", "."]
numbers = [str(n) for n in range(0, 100)]
years = ["1999", "2005", "2010", "2015", "2020", "2024"]

def leet(s):
    table = str.maketrans("aeios", "@310$")
    return s.translate(table)

variants = {
    base.lower(),
    base.capitalize(),
    base.upper(),
    leet(base.lower()),
}

wordlist = set()

def add(word):
    """Dodaje reč samo ako nismo prešli limit."""
    if len(wordlist) < MAX_WORDS:
        wordlist.add(word)

for v in variants:
    add(v)

for v in variants:
    for n in numbers:
        add(v + n)
        if len(wordlist) >= MAX_WORDS:
            break
    if len(wordlist) >= MAX_WORDS:
        break

for v in variants:
    for y in years:
        add(v + y)
        if len(wordlist) >= MAX_WORDS:
            break
    if len(wordlist) >= MAX_WORDS:
        break

for v in variants:
    for s in symbols:
        add(v + s)
        if len(wordlist) >= MAX_WORDS:
            break
    if len(wordlist) >= MAX_WORDS:
        break

for w in sorted(wordlist):
    print(w)
