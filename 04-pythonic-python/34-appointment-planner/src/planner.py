"""A small appointment planner built on datetime and pathlib."""
import calendar
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

OPEN = time(9, 0)
CLOSE = time(17, 0)
DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
FORMAT = "%Y-%m-%d %H:%M"


def parse_when(text):
    """'2026-03-02 09:30' -> datetime. Raises ValueError for anything that is not a real date and time."""
    return datetime.strptime(text.strip(), FORMAT)


def day_name(day):
    return DAY_NAMES[day.weekday()]               # weekday(): Monday is 0, Sunday is 6


def is_working_day(day):
    return day.weekday() < 5


def next_working_day(day):
    """The day after `day` that is Monday to Friday."""
    day += timedelta(days=1)
    while not is_working_day(day):
        day += timedelta(days=1)
    return day


def days_until(today, target):
    """Whole days from today to target. Negative if the target is in the past. `today` is passed in."""
    return (target - today).days


def last_day_of_month(year, month):
    return calendar.monthrange(year, month)[1]    # (weekday of the 1st, number of days)


def is_leap(year):
    return calendar.isleap(year)


def add_months(day, months):
    """Move a date by whole months, clipping to the end of a short month (31 Jan + 1 month = 28/29 Feb)."""
    index = day.year * 12 + (day.month - 1) + months
    year, month = divmod(index, 12)
    month += 1
    return day.replace(year=year, month=month, day=min(day.day, last_day_of_month(year, month)))


def to_utc(moment, offset_hours):
    """Convert a local time to UTC, given its fixed offset (a plain number of hours, such as +2)."""
    local = moment.replace(tzinfo=timezone(timedelta(hours=offset_hours)))
    return local.astimezone(timezone.utc)


@dataclass(frozen=True)
class Appointment:
    title: str
    start: datetime
    minutes: int

    @property
    def end(self):
        return self.start + timedelta(minutes=self.minutes)

    def overlaps(self, other):
        """Touching is fine (one ends at 10:00, the next starts at 10:00). Sharing any time is not."""
        return self.start < other.end and other.start < self.end

    def __str__(self):
        return f"{self.start:%H:%M}-{self.end:%H:%M} {self.title}"


class Planner:
    def __init__(self):
        self.appointments = []

    def book(self, title, start, minutes):
        if minutes <= 0:
            raise ValueError("an appointment needs a positive length")
        appointment = Appointment(title, start, minutes)
        if not is_working_day(start.date()):
            raise ValueError(f"{start.date()} is a {day_name(start.date())}, not a working day")
        if start.time() < OPEN or appointment.end.time() > CLOSE or appointment.end.date() != start.date():
            raise ValueError("an appointment must fit between 09:00 and 17:00")
        for other in self.appointments:
            if appointment.overlaps(other):
                raise ValueError(f"clashes with {other.title} ({other})")
        self.appointments.append(appointment)
        self.appointments.sort(key=lambda a: a.start)
        return appointment

    def agenda(self, day):
        return [a for a in self.appointments if a.start.date() == day]

    def free_slots(self, day, minutes):
        """Gaps on `day` that are at least `minutes` long, as (start, end) times."""
        cursor = datetime.combine(day, OPEN)
        closing = datetime.combine(day, CLOSE)
        gaps = []
        for appointment in self.agenda(day):
            if appointment.start - cursor >= timedelta(minutes=minutes):
                gaps.append((cursor.time(), appointment.start.time()))
            cursor = max(cursor, appointment.end)
        if closing - cursor >= timedelta(minutes=minutes):
            gaps.append((cursor.time(), closing.time()))
        return gaps

    def first_free(self, after, minutes):
        """The earliest datetime from `after` on that has a free gap of `minutes`, looking up to 30 days ahead."""
        day = after.date()
        for _ in range(30):
            if is_working_day(day):
                for start, end in self.free_slots(day, minutes):
                    candidate = datetime.combine(day, start)
                    if candidate >= after:
                        return candidate
                    if datetime.combine(day, end) - after >= timedelta(minutes=minutes):
                        return after
            day += timedelta(days=1)
            after = max(after, datetime.combine(day, OPEN))
        return None

    def total_minutes(self, day):
        return sum(a.minutes for a in self.agenda(day))


def save(planner, folder):
    """Write one line per appointment to <folder>/diary.txt. Creates the folder if needed."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    lines = [f"{a.start:{FORMAT}}|{a.minutes}|{a.title}" for a in planner.appointments]
    path = folder / "diary.txt"
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return path


def load(folder):
    planner = Planner()
    path = Path(folder) / "diary.txt"
    if not path.exists():
        return planner
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            when, minutes, title = line.split("|", 2)
            planner.book(title, parse_when(when), int(minutes))
    return planner


def describe_path(path):
    """The parts of a path that pathlib gives you without any string slicing."""
    path = Path(path)
    return {"name": path.name, "stem": path.stem, "suffix": path.suffix,
            "parent": path.parent.name, "as_txt": path.with_suffix(".txt").name}
