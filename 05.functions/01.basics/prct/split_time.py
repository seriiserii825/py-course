def split_time(seconds):
    hours = seconds // 3600
    minute_in_seconds = seconds % 3600
    minutes = minute_in_seconds // 60
    remain_seconds = minute_in_seconds % 60
    return hours, minutes, remain_seconds


def format_time(seconds):
    hours, minutes, remain_seconds = split_time(seconds)
    return f"{hours:02}:{minutes:02}:{remain_seconds:02}"


print(f"{format_time(3692)}: format_time(3662)")
print(f"{format_time(7384)}: format_time(7384)")
