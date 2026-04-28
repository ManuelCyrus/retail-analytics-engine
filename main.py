import time
from loader import load_data
from queries import (
    occupancy_by_zone,
    avg_dwell_time_by_zone,
    peak_occupancy,
    compare_days,
    top_k_zones,
    top_k_time_blocks,
    top_k_dwell_zones,
    zone_flow,
    query_pattern_search,
    detect_anomalies,
    composite_query,
    demographic_profile
)


def measure(func, *args):
    start = time.time()
    res = func(*args)
    end = time.time()
    print(f"\nTempo: {(end - start) * 1000:.2f} ms")
    return res


def menu(events, zone_index):
    while True:
        print("\n--- RETAIL ANALYTICS ENGINE ---")
        print("1 - Occupancy by zone")
        print("2 - Avg dwell time per zone/hour")
        print("3 - Peak occupancy")
        print("4 - Compare days")
        print("5 - Top-K zones")
        print("6 - Top-K time blocks")
        print("7 - Top-K dwell zones")
        print("8 - Zone flow")
        print("9 - Pattern search (KMP)")
        print("10 - Anomaly detection")
        print("11 - Composite query")
        print("12 - Demographic profile")
        print("0 - Exit")

        op = input("Choose: ")

        if op == "1":
            res = measure(occupancy_by_zone, zone_index)
            print(res)

        elif op == "2":
            res = measure(avg_dwell_time_by_zone, zone_index)
            print(res)

        elif op == "3":
            res = measure(peak_occupancy, events)
            print("Pico:", res)

        elif op == "4":
            d1 = input("Day 1 (YYYY-MM-DD): ")
            d2 = input("Day 2 (YYYY-MM-DD): ")
            res = measure(compare_days, events, d1, d2)
            print(res)

        elif op == "5":
            k = int(input("K: "))
            res = measure(top_k_zones, zone_index, k)
            print(res)

        elif op == "6":
            k = int(input("K: "))
            res = measure(top_k_time_blocks, events, k)
            print(res)

        elif op == "7":
            k = int(input("K: "))
            res = measure(top_k_dwell_zones, zone_index, k)
            print(res)

        elif op == "8":
            res = measure(zone_flow, events)
            print(res[:10])

        elif op == "9":
            pattern = input("Pattern: ")
            res = measure(query_pattern_search, events, pattern)
            print("Occurrences:", res)

        elif op == "10":
            res = measure(detect_anomalies, zone_index)
            print(res)

        elif op == "11":
            zone = input("Zone (or empty): ") or None
            gender = input("Gender (or empty): ") or None
            age = input("Age (or empty): ") or None
            res = measure(composite_query, events, zone, gender, age)
            print(res)

        elif op == "12":
            zone = input("Zone: ")
            res = measure(demographic_profile, zone_index, zone)
            print(res)

        elif op == "0":
            break


def main():
    print("Loading events.csv...")
    events, zone_index = load_data("events.csv")

    print(f"{len(events)} events loaded")
    menu(events, zone_index)


if __name__ == "__main__":
    main()
