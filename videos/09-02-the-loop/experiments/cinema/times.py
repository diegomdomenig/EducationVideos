def ends_at(start, minutes):
    hour, minute = start.split(":")
    total = int(hour) * 60 + int(minute) + minutes
    return f"{total // 60:02d}:{total % 60:02d}"
