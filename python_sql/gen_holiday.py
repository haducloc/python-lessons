from datetime import date, timedelta
import calendar
import csv
from collections import defaultdict


def nth_weekday(year, month, weekday, n):
    """Return the date of the nth occurrence of a given weekday in a month."""
    if n > 0:
        first_day = date(year, month, 1)
        first_weekday = first_day.weekday()
        day = 1 + (weekday - first_weekday) % 7 + (n - 1) * 7
        return date(year, month, day)
    else:  # e.g., last Friday
        last_day = date(year, month, calendar.monthrange(year, month)[1])
        last_weekday = last_day.weekday()
        day = last_day.day - (last_weekday - weekday) % 7 + (n + 1) * 7
        return date(year, month, day)


def observed(d):
    """Adjusts holiday observance if it falls on a weekend."""
    if d.weekday() == 5:  # Saturday
        return d - timedelta(days=1)
    elif d.weekday() == 6:  # Sunday
        return d + timedelta(days=1)
    return d


def nebraska_holidays(year):
    """Returns Nebraska state holidays (with observed dates)."""
    holidays = {
        "New Year's Day": date(year, 1, 1),
        "Martin Luther King Jr. Day": nth_weekday(year, 1, 0, 3),
        "President's Day": nth_weekday(year, 2, 0, 3),
        "Arbor Day": nth_weekday(year, 4, 4, -1),
        "Memorial Day": nth_weekday(year, 5, 0, -1),
        "Juneteenth": date(year, 6, 19),
        "Independence Day": date(year, 7, 4),
        "Labor Day": nth_weekday(year, 9, 0, 1),
        "Columbus Day": nth_weekday(year, 10, 0, 2),
        "Veterans Day": date(year, 11, 11),
        "Thanksgiving Day": nth_weekday(year, 11, 3, 4),
        "Day after Thanksgiving": nth_weekday(year, 11, 4, 4),
        "Christmas Day": date(year, 12, 25),
    }

    observed_holidays = defaultdict(list)
    for name, day in holidays.items():
        observed_day = observed(day)
        if observed_day != day:  # distinguish observed dates
            observed_holidays[observed_day].append(f"{name} (Observed)")
        else:
            observed_holidays[observed_day].append(name)
    return observed_holidays


def weekends(year):
    """Returns all Saturdays and Sundays for the given year."""
    weekends = defaultdict(list)
    d = date(year, 1, 1)
    while d.year == year:
        if d.weekday() == 5:
            weekends[d].append("Saturday")
        elif d.weekday() == 6:
            weekends[d].append("Sunday")
        d += timedelta(days=1)
    return weekends


def generate_master_csv(start_year, end_year, filename="nebraska_days_master.csv"):
    """Generates a single CSV with holidays and weekends for a year range."""
    with open(filename, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["holiday_year", "holiday_date", "holiday_name", "type"])

        for year in range(start_year, end_year + 1):
            holidays = nebraska_holidays(year)
            wknds = weekends(year)

            combined = defaultdict(list)
            for day, names in holidays.items():
                for name in names:
                    combined[day].append((name, "holiday"))
            for day, names in wknds.items():
                for name in names:
                    combined[day].append((name, "weekend"))

            for day in sorted(combined):
                names_seen = set()
                for name, kind in combined[day]:
                    if name not in names_seen:  # avoid duplicates
                        writer.writerow(
                            [day.year, day.strftime("%Y-%m-%d"), name, kind]
                        )
                        names_seen.add(name)


if __name__ == "__main__":
    # Example: generate one CSV for 2025–2030
    generate_master_csv(2025, 2028)
    print("Master CSV generated: nebraska_days_master.csv")
