from datetime import datetime

class Event:
    def __init__(self, event_id, timestamp, zone, event_type, duration, gender, age):
        self.event_id = event_id
        self.timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
        self.zone = zone
        self.event_type = event_type
        self.duration = int(duration)
        self.gender = gender
        self.age = age