import threading


def run_in_thread(fn, *args):
    t = threading.Thread(target=fn, args=args)
    t.start()
