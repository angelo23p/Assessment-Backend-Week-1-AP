"""Functions for working with dates."""

from datetime import datetime, date


def convert_to_datetime(date_val: str) -> datetime:

    try:
        conversion = datetime.strptime(date_val, "%d.%m.%Y")
        
        return conversion

    except:
        raise ValueError( "Unable to convert value to datetime.")

def get_days_between(first: datetime, last: datetime) -> int:

    if not isinstance(first, datetime) or not isinstance(last, datetime):

        raise TypeError("Datetimes required.")

    difference_days = last - first

    return difference_days.days

def get_day_of_week_on(date_val: datetime) -> str:

    if not isinstance(date_val, datetime):
        raise TypeError("Datetime required.")

    converted_day_of_week = date_val.strftime("%A")

    return converted_day_of_week


def get_current_age(birthdate: date) -> int:

    if not isinstance(birthdate, date):
        raise TypeError("Date required.")

    today = date.today()

    day = birthdate.day
    month = birthdate.month
    year = birthdate.year

    initial_age = today.year - year

    today_month_and_day = (today.month, today.day)

    birthdate_month_and_day = (month, day)

    if birthdate_month_and_day > today_month_and_day:

        return initial_age -1

    else:
        return initial_age 