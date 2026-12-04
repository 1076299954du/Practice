import datetime


def get_date_range(begin_date, end_date):
    date_list = []
    while begin_date <= end_date:
        date_list.append(begin_date)
        begin_date_obj = datetime.datetime.strptime(begin_date, "%Y-%m-%d")
        day1_timedalta = datetime.timedelta(days=1)
        begin_date = (begin_date_obj + day1_timedalta).strftime("%Y-%m-%d")
    return date_list


begin_date = "2023-06-24"
end_date = "2023-10-19"
date_list = get_date_range(begin_date, end_date)
print(date_list)
