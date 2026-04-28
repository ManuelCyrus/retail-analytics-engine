from models import Event
from structures import DynamicArray, HashTable

def load_data(filename):
    events = DynamicArray()
    zone_index = HashTable()

    with open(filename, "r") as f:
        next(f)

        for line in f:
            parts = line.strip().split(",")

            e = Event(*parts)
            events.append(e)

            # index por zona
            zone_events = zone_index.get(e.zone)
            if zone_events is None:
                zone_events = DynamicArray()
                zone_index.put(e.zone, zone_events)

            zone_events.append(e)

    return events, zone_index