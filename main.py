from Collections.MET.MET import MET
from Collections.NationalGalleryOfArt.NationalGalleryOfArt import NationalGalleryOfArt

import signal
import time

# met = MET()
# met.load_collection()
# met.pre_filter_collection(None)

running = True

collections = []


def handle_shutdown(signum, frame):
    global running
    print("Shutdown signal received, stopping")
    running = False


def setup():
    collections.append(MET())
    collections.append(NationalGalleryOfArt())
    load_collections(collections)
    pre_filter(collections)


def load_collections(collections):
    for collection in collections:
        collection.load_collection()


def pre_filter(collections):
    for collection in collections:
        collection.pre_filter_collection(None)


def main():
    signal.signal(signal.SIGINT, handle_shutdown)
    signal.signal(signal.SIGTERM, handle_shutdown)

    print("Service starting ....")
    # while running:
    #     do_work()
    #     time.sleep(2)
    #
    setup()
    print("Service stopping")


def do_work():
    print("doing something")


if __name__ == "__main__":
    main()
