from datetime import datetime

def format_current_date():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

if __name__ == "__main__":
    print(format_current_date())
