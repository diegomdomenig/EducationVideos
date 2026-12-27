from times import ends_at


def poster_line(title, start, minutes):
    end = ends_at(start, minutes)
    return f"{title} {start}-{end}"
