import threading


def run_in_thread(fn, *args):
    """Run a function in a background thread."""

    t = threading.Thread(target=fn, args=args)
    t.start()
