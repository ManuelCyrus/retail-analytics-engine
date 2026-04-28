from structures import MaxHeap
from algorithms.string_matching import kmp_search
from collections import defaultdict
import math


# ----------------------------
# QUERY 1 - Occupancy by zone
# ----------------------------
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
        for j in range(i + 1, len(result)):
            if result[j][1] > result[max_idx][1]:
                max_idx = j
        result[i], result[max_idx] = result[max_idx], result[i]

    return result


# ----------------------------
# QUERY 2 - Avg dwell time per hour
# ----------------------------
def avg_dwell_time_by_zone(zone_index):
    result = defaultdict(lambda: defaultdict(list))

    for zone in zone_index.keys():
        events = zone_index.get(zone)

        for i in range(len(events)):
            e = events.get(i)

            if e.event_type == "linger":
                hour = e.timestamp.hour
                result[zone][hour].append(e.duration)

    final = []

    for zone in result:
        for hour in result[zone]:
            avg = sum(result[zone][hour]) / len(result[zone][hour])
            final.append((zone, hour, avg))

    return final


# ----------------------------
# QUERY 3 - Peak occupancy
# ----------------------------
def peak_occupancy(events):
    timeline = []

    for i in range(len(events)):
        e = events.get(i)

        if e.event_type == "entry":
            timeline.append((e.timestamp, 1))
        elif e.event_type == "exit":
            timeline.append((e.timestamp, -1))

    for i in range(1, len(timeline)):
        key = timeline[i]
        j = i - 1

        while j >= 0 and timeline[j][0] > key[0]:
            timeline[j + 1] = timeline[j]
            j -= 1

        timeline[j + 1] = key

    current = 0
    max_people = 0
    best_time = None

    for t, change in timeline:
        current += change
        if current > max_people:
            max_people = current
            best_time = t

    return best_time, max_people


# ----------------------------
# QUERY 4 - Compare days
# ----------------------------
def compare_days(events, day1, day2):
    def stats(day):
        total = 0
        duration = 0
        zones = defaultdict(int)

        for i in range(len(events)):
            e = events.get(i)

            if e.timestamp.date() == day:
                if e.event_type == "entry":
                    total += 1
                if e.event_type == "linger":
                    duration += e.duration
                    zones[e.zone] += 1

        top_zone = max(zones, key=zones.get) if zones else None

        return total, duration, top_zone

    return stats(day1), stats(day2)


# ----------------------------
# QUERY 5 - Top-K zones
# ----------------------------
def top_k_zones(zone_index, k):
    heap = MaxHeap()

    for zone in zone_index.keys():
        events = zone_index.get(zone)
        count = 0

        for i in range(len(events)):
            if events.get(i).event_type == "entry":
                count += 1

        heap.insert((zone, count))

    result = []

    for _ in range(k):
        val = heap.extract_max()
        if val:
            result.append(val)

    return result


# ----------------------------
# QUERY 6 - Top-K time blocks
# ----------------------------
def top_k_time_blocks(events, k):
    blocks = defaultdict(int)

    for i in range(len(events)):
        e = events.get(i)

        if e.event_type == "entry":
            minute = (e.timestamp.minute // 30) * 30
            key = (e.timestamp.hour, minute)
            blocks[key] += 1

    heap = MaxHeap()

    for b in blocks:
        heap.insert((b, blocks[b]))

    result = []

    for _ in range(k):
        val = heap.extract_max()
        if val:
            result.append(val)

    return result


# ----------------------------
# QUERY 7 - Avg dwell time ranking
# ----------------------------
def top_k_dwell_zones(zone_index, k):
    heap = MaxHeap()

    for zone in zone_index.keys():
        events = zone_index.get(zone)
        total = 0
        count = 0

        for i in range(len(events)):
            e = events.get(i)

            if e.event_type == "linger":
                total += e.duration
                count += 1

        if count > 0:
            heap.insert((zone, total / count))

    result = []

    for _ in range(k):
        val = heap.extract_max()
        if val:
            result.append(val)

    return result


# ----------------------------
# QUERY 8 - Flow between zones (simplified)
# ----------------------------
def zone_flow(events):
    transitions = defaultdict(int)

    prev = None

    for i in range(len(events)):
        e = events.get(i)

        if e.event_type == "entry":
            if prev:
                transitions[(prev, e.zone)] += 1
            prev = e.zone

    return sorted(transitions.items(), key=lambda x: x[1], reverse=True)


# ----------------------------
# QUERY 9 - KMP Pattern Search
# ----------------------------
def build_zone_sequence(events):
    sequence = []

    for i in range(len(events)):
        e = events.get(i)
        if e.event_type == "entry":
            sequence.append(e.zone)

    return "-".join(sequence)


def query_pattern_search(events, pattern):
    sequence = build_zone_sequence(events)
    return kmp_search(sequence, pattern)


# ----------------------------
# QUERY 10 - Anomalies (basic)
# ----------------------------
def detect_anomalies(zone_index):
    anomalies = []

    for zone in zone_index:
        events = zone_index.get(zone)

        hourly = defaultdict(int)

        for i in range(len(events)):
            e = events.get(i)
            if e.event_type == "entry":
                hourly[e.timestamp.hour] += 1

        values = list(hourly.values())

        if not values:
            continue

        mean = sum(values) / len(values)
        std = math.sqrt(sum((x - mean) ** 2 for x in values) / len(values))

        for hour in hourly:
            if abs(hourly[hour] - mean) > 2 * std:
                anomalies.append((zone, hour, hourly[hour]))

    return anomalies


# ----------------------------
# QUERY 11 - Composite filters (basic)
# ----------------------------
def composite_query(events, zone=None, gender=None, age=None):
    count = 0

    for i in range(len(events)):
        e = events.get(i)

        if zone and e.zone != zone:
            continue
        if gender and e.gender != gender:
            continue
        if age and e.age_range != age:
            continue

        count += 1

    return count


# ----------------------------
# QUERY 12 - Demographic profile
# ----------------------------
def demographic_profile(zone_index, zone):
    gender = defaultdict(int)
    age = defaultdict(int)

    events = zone_index.get(zone)

    for i in range(len(events)):
        e = events.get(i)

        gender[e.gender] += 1
        age[e.age_range] += 1

    return gender, age