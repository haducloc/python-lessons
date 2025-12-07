from datetime import datetime
dates = ["2025-11-07", "Nov 7, 2025"]
for d in dates:
    try:
        print(datetime.strptime(d, "%Y-%m-%d"))
    except ValueError:
        print(datetime.strptime(d, "%b %d, %Y"))
