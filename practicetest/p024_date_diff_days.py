import datetime


def get_diff_days(pdate, days, seconds):
    pdate_obj = datetime.datetime.strptime(pdate, "%Y-%m-%d")
    time_gap = datetime.timedelta(days=days, seconds=seconds)
    pdate_result = pdate_obj - time_gap
    return pdate_result.strftime("%Y-%m-%d %H:%M:%S")


print(get_diff_days("2023-10-18", 7, 30))
