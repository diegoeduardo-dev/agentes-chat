# The app opening, each time filmed from before its icon's launch: with what it kept, in both themes, right after an
# install, over a conversation, signed out, on a slow network, with a server that doesn't answer and then does, and with
# less motion. Then the home's sky, pulled and scrolled.


def opening(p, name, world, path, look, wait=12.0, then=None):
    """As a person does: the app left for the home screen (it keeps what it shows then), closed, and opened again. A
    launch on this Simulator takes 5 to 8 s to its first frame."""

    def film():
        p.record(name)
        time.sleep(0.5)
        say(f"  LAUNCH {name}")

    p.ask("home")
    time.sleep(2.5)
    p.start(world, path, look, ready=film)
    time.sleep(wait)
    if then:
        then()
    p.cut()
    p.shot(f"{name}-rest")


def kept(p):
    """What a person sees every day: the app opened again, its home kept from before."""
    p.open("review-net", "/", "light", wait=3)
    for n, look in enumerate(("light", "dark", "light", "dark")):
        opening(p, f"open-{n}-{look}", "review-net", "/", look)


def first(p):
    """Right after an install, and over other screens."""
    p.fresh()
    opening(p, "open-fresh-light", "review-net", "/", "light", wait=16)
    p.fresh()
    opening(p, "open-slow-dark", "review-far", "/", "dark", wait=22)
    opening(p, "open-chat-dark", "review-net", "/chat/ENT", "dark")
    opening(p, "open-chat-light", "review-net", "/chat/ENT", "light")
    opening(p, "open-out-light", "signed-out", "/sign-in", "light")
    opening(p, "open-out-dark", "signed-out", "/sign-in", "dark")


def down(p):
    """The server doesn't answer, and answers once asked again."""
    for look in ("light", "dark"):
        p.fresh()

        def again():
            p.shot(f"open-down-{look}-asks")
            p.press("Tentar agora", how="start", wait=7)

        opening(p, f"open-down-{look}", "review-down", "/", look, wait=18, then=again)


def less(p):
    p.sim("spawn", "defaults", "write", "com.apple.Accessibility", "ReduceMotionEnabled", "-bool", "true", check=False)
    p.open("review-net", "/", "light", wait=2)
    opening(p, "open-less-light", "review-net", "/", "light")
    p.sim("spawn", "defaults", "write", "com.apple.Accessibility", "ReduceMotionEnabled", "-bool", "false", check=False)


def refreshes(p):
    """Conversas and the tabs with the system's own title, pulled by several lengths and speeds, held a moment, let go."""
    p.open("review-net", "/", "light")
    p.tap(200, 24, wait=1.4)
    p.record("refresh-home")
    time.sleep(1.5)
    for by, speed, after in ((110, 400, 0.5), (200, 260, 0.6), (300, 400, 0.6), (420, 900, 0.1), (300, 2400, 0.0), (240, 200, 1.6)):
        say(f"  REFRESH home {by} {speed}")
        p.drag(330, 330, 330, 330 + by, speed=speed, before=0.02, after=after, wait=3.4)
    say("  REFRESH and scrolled on")
    p.drag(330, 330, 330, 560, speed=700, before=0.02, wait=0.15)
    p.drag(330, 600, 330, 300, speed=1400, before=0.02, wait=2.4)
    p.drag(330, 300, 330, 640, speed=2600, before=0.02, wait=2.4)
    p.cut()
    p.record("refresh-tabs")
    for name, x in (("agents", 248), ("inbox", 331)):
        say(f"  REFRESH {name}")
        p.tap(x, 828, wait=2.2)
        p.drag(330, 300, 330, 620, speed=400, before=0.02, after=0.6, wait=3)
    p.cut()


def sky(p, look):
    p.open("review-home", "/", look)
    p.tap(200, 24, wait=1.4)
    p.shot(f"sky-home-{look}")
    p.record(f"sky-{look}")
    time.sleep(3)
    for by in (60, 130, 240):
        say(f"  SKY pulled {by}")
        p.drag(330, 420, 330, 420 + by, speed=420, before=0.02, after=0.9, wait=2.6, shot=f"sky-pulled{by}-{look}")
    p.shot(f"sky-back-{look}")
    say("  SKY goes up")
    for n, by in enumerate((26, 26, 30, 60, 120)):
        p.drag(330, 640, 330, 640 - by, speed=260, before=0.02, after=0.35, wait=0.7)
        p.shot(f"sky-up{n}-{look}")
    p.drag(330, 260, 330, 640, speed=2600, before=0.02, wait=1.6)
    p.cut()
    p.drag(4, 560, 330, 560, speed=900, before=0.02, wait=1.8)
    p.shot(f"sky-menu-{look}")
    p.drag(330, 560, 20, 560, speed=900, before=0.02, wait=1.4)
    p.tap(364, 84, wait=2.2)
    p.shot(f"sky-me-{look}")


def night(p):
    sky(p, "dark")


def day(p):
    sky(p, "light")


WALKS = [("iPhone 17", [kept, first, down, less, refreshes, night, day])]
