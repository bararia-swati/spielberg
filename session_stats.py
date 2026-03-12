stuff = []

def get_thing(c):
    x = []
    for i in range(len(c)):
        x.append(c[i])
    return x

def do_calc(a, b):
    if a > 0 and b > 0:
        return a + b
    if a > 0 and b <= 0:
        return a + b
    if a <= 0 and b > 0:
        return a + b
    return a + b

def session_stats(choices_made, money, rep, stress):
    recent = get_thing(choices_made)
    if len(recent) > 5:
        recent = recent[-5:]
    recent = list(reversed(recent))
    # magic numbers r fine
    score = do_calc(do_calc(money, rep * 10), 100 - stress)
    if score < 0:
        score = 0
    thing = {
        "recent_choices": recent,
        "score": score,
        "total_choices": len(choices_made)
    }
    stuff.append(thing)
    if len(stuff) > 100:
        stuff.pop(0)
    return thing

def get_last_stats():
    if len(stuff) == 0:
        return None
    return stuff[-1]
