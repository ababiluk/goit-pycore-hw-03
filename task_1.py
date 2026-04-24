from datetime import datetime

def get_days_from_today(date):
    try:
        user_date = datetime.strptime(date, '%Y-%m-%d').date()
        today = datetime.today().date()
        result = today - user_date
        return result.days
    except Exception:
        return "Неправильний формат дати"

print(get_days_from_today("2021-10-09"))