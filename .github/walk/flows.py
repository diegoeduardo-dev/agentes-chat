# The first change of filter after a launch, told apart from the ones after it; the filters at a large text size, whose
# chosen one must be whole in the capsule; and a pin at a conversation's end, which must move nothing.


def onscreen(p, text, low=130, high=640):
    for index in range(4):
        at = p.find(text, how="in", index=index, wait=1.2 if index == 0 else 0.3)
        if not at:
            return None
        middle = at[1] + at[3] / 2
        if low < middle < high:
            return at
    return None


def change(p, words, tag):
    for n, word in enumerate(words):
        say(f"  FILTER {tag} {n}: {word}")
        p.press(word, how="start", wait=1.6)
    p.shot(f"first-{tag}")


def cold(p):
    """Right after the launch, after a haptic of its own (the menu's), and once every hidden place is drawn."""
    for look in ("dark", "light"):
        p.open("review-home", "/", look, wait=0.6)
        p.record(f"cold-now-{look}")
        time.sleep(1.0)
        change(p, ("Não lidas", "Todas", "Não lidas", "Todas"), f"now-{look}")
        p.cut()
        p.open("review-home", "/", look, wait=0.6)
        p.record(f"cold-menu-{look}")
        time.sleep(1.0)
        p.drag(4, 560, 330, 560, speed=900, before=0.02, wait=1.4)
        p.shot(f"cold-menu-open-{look}")
        p.drag(330, 560, 20, 560, speed=900, before=0.02, wait=1.4)
        change(p, ("Não lidas", "Todas", "Não lidas", "Todas"), f"menu-{look}")
        p.cut()
        p.open("review-home", "/", look, wait=0.6)
        p.record(f"cold-late-{look}")
        time.sleep(14)
        change(p, ("Não lidas", "Todas", "Não lidas", "Todas"), f"late-{look}")
        p.cut()


def letters(p):
    """At a large text size the three choices don't fit the capsule's width: the chosen one comes whole into it."""
    p.sim("ui", "content_size", "accessibility-large")
    for look in ("dark", "light"):
        p.open("review-home", "/", look)
        p.shot(f"letters-{look}")
        p.record(f"letters-{look}")
        for word, tag in (("Não lidas", "unread"), ("Esperando", "waiting"), ("Todas", "all")):
            p.press(word, how="start", wait=1.8)
            p.shot(f"letters-{tag}-{look}")
        p.cut()
    p.sim("ui", "content_size", "large")


def pin(p):
    """A message pinned and unpinned with the conversation at its end, twice in each theme."""
    for look in ("dark", "light"):
        p.open("review-home", "/chat/ENT", look)
        p.record(f"pin-{look}")
        time.sleep(1.0)
        mine, his = ("Ótimo. Manda um cupom", "mine"), ("O frete apareceu zerado", "his")
        for turn in range(2):
            for action, (text, name) in (("Fixar", mine), ("Fixar", his), ("Desafixar", mine), ("Desafixar", his)):
                at = onscreen(p, text)
                if not at:
                    say(f"  ? no message in sight: {text}")
                    p.shot(f"pin-{look}-{turn}-{action}-{name}-none")
                    continue
                x, y = 280 if name == "mine" else 150, at[1] + at[3] / 2 + (0 if name == "mine" else 14)
                say(f"  PIN {turn} {action} {name}: {text} at {x},{y:.0f}")
                p.hold(x, y, 0.9, wait=1.6)
                if not p.find(action, how="is", wait=0.8):
                    p.press("Mais", how="is", wait=1.2)
                p.press(action, how="is", wait=3.0)
                p.shot(f"pin-{look}-{turn}-{action}-{name}")
        p.cut()


WALKS = [("iPhone 17", [cold, letters, pin])]
