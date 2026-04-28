import time
from loader import load_data
from queries import occupancy_by_zone, top_k_zones, peak_occupancy
from datetime import datetime


def measure(func, *args):
    start = time.time()
    res = func(*args)
    end = time.time()
    print(f"\nTempo: {(end-start)*1000:.2f} ms")
    return res


def menu(events, zone_index):
    while True:
        print("\n1 - Ocupação por zona")
        print("2 - Top-K zonas")
        print("3 - Pico de ocupação")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            res = measure(occupancy_by_zone, zone_index)
            for r in res:
                print(r)

        elif op == "2":
            k = int(input("K: "))
            res = measure(top_k_zones, zone_index, k)
            for r in res:
                print(r)

        elif op == "3":
            res = measure(peak_occupancy, events)
            print("Pico:", res)

        elif op == "0":
            break


def main():
    print("A carregar events.csv...")
    events, zone_index = load_data("events.csv")

    print(f"{len(events)} eventos carregados")
    menu(events, zone_index)


if __name__ == "__main__":
    main()