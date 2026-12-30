table = [
    [8, 9, 10],
    [5, 6, 7],
    [10, 10, 9],
]

rows_avg = []

for row in table:
    avg = sum(row) / len(row)
    print(f"{row}: row - {avg:.1f}: avg")
    rows_avg.append(avg)

total_avg = sum(rows_avg) / len(rows_avg)
print(f"{total_avg:.1f}: total_avg")
