import datetime

# Convert block explorer timestamp to human-readable format
def convert_timestamp(unix_time):
    readable_date = datetime.datetime.fromtimestamp(unix_time)
    return readable_date.strftime('%Y-%m-%d %H:%M:%S')

# Example block timestamp
block_ts = 1720173295
print(f"Human Date: {convert_timestamp(block_ts)}")
