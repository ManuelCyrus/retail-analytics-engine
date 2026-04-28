from structures import MaxHeap
from datetime import timedelta


# Query 1
def occupancy_by_zone(zone_index, start=None, end=None):
    result = []

    for zone in zone_index.keys():
        events = zone_index.get(zone)
        count = 0

        for i in range(len(events)):
            e = events.get(i)

            if e.event_type == "entry":
                if start and e.timestamp < start:
                    continue
                if end and e.timestamp > end:
                    continue
                count += 1

        result.append((zone, count))

    # selection sort
    for i in range(len(result)):
        max_idx = i
        for j in range(i+1, len(result)):
            if result[j][1] > result[max_idx][1]:
                max_idx = j
        result[i], result[max_idx] = result[max_idx], result[i]

    return result


# Query 5
def top_k_zones(zone_index, k):
    heap = MaxHeap()

    for zone in zone_index.keys():
        events = zone_index.get(zone)
        count = 0

        for i in range(len(events)):
            if events.get(i).event_type == "entry":
                count += 1

        heap.insert((zone, count))

    res = []
    for _ in range(k):
        val = heap.extract_max()
        if val:
            res.append(val)

    return res


# Query 3 (Picos - versão inicial)
def peak_occupancy(events):
    timeline = []

    for i in range(len(events)):
        e = events.get(i)

        if e.event_type == "entry":
            timeline.append((e.timestamp, 1))
        elif e.event_type == "exit":
            timeline.append((e.timestamp, -1))

    # ordenar por timestamp (insertion sort)
    for i in range(1, len(timeline)):
        key = timeline[i]
        j = i - 1
        while j >= 0 and timeline[j][0] > key[0]:
            timeline[j+1] = timeline[j]
            j -= 1
        timeline[j+1] = key

    current = 0
    max_people = 0
    best_time = None

    for t, change in timeline:
        current += change
        if current > max_people:
            max_people = current
            best_time = t

    return best_time, max_people