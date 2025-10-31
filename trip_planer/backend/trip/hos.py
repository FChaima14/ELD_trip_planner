from datetime import datetime, timedelta, timezone
STAT_OFF, STAT_SB, STAT_DRIVE, STAT_ON = "OFF","SB","DRIVE","ON"


class Segment:
    def __init__(self, start, end, status, note=""):
        self.start, self.end, self.status, self.note = start, end, status, note


def minutes(h): return int(round(h*60))


def plan_schedule(total_drive_hours, current_cycle_used_hours, start_dt=None):
    if start_dt is None:
        start_dt = datetime.now(timezone.utc).replace(second=0, microsecond=0)

    segs = []
    drive_left = minutes(total_drive_hours)
    drive_clock = 11*60
    shift_clock = 14*60
    break_clock = 8*60  # driving only

    t = start_dt
    def add(stat, mins, note=""):
        nonlocal t, drive_clock, shift_clock, break_clock
        if mins <= 0: return
        s, e = t, t + timedelta(minutes=mins)
        segs.append(Segment(s,e,stat,note))
        if stat in (STAT_DRIVE, STAT_ON):
            shift_clock -= mins
            if stat == STAT_DRIVE:
                drive_clock -= mins; break_clock -= mins
        t = e

    add(STAT_ON, 60, "Pickup")

    while drive_left > 0:
        if break_clock <= 0:
            add(STAT_OFF, 30, "30-min break"); break_clock = 8*60; continue
        if drive_clock <= 0 or shift_clock <= 0:
            add(STAT_OFF, 10*60, "10h reset")
            drive_clock, shift_clock, break_clock = 11*60, 14*60, 8*60
            continue
        chunk = min(drive_left, drive_clock, shift_clock, 4*60)
        add(STAT_DRIVE, chunk, "Driving")
        drive_left -= chunk

    add(STAT_ON, 60, "Drop-off")
    return segs


def bucket_by_day(segments):
    days = {}
    for s in segments:
        cur = s.start
        while cur < s.end:
            end_day = (cur.replace(hour=0, minute=0, second=0, microsecond=0)
                       + timedelta(days=1))
            slice_end = min(end_day, s.end)
            key = cur.date().isoformat()
            days.setdefault(key, []).append(Segment(cur, slice_end, s.status, s.note))
            cur = slice_end
    return days
