def start_T(process):
    st_Counter = 0
    startTime = {}

    sort_process = dict(sorted(process.items(), key=lambda item: item[1][0]))

    for key, value in sort_process.items():
        startTime[key] = st_Counter
        st_Counter += value[1]

    ordered_ST = dict(sorted(startTime.items(), key=lambda item: int(item[0])))

    return ordered_ST

processlist = {}

n = int(input("Number of processes: "))
for i in range(n):
    print()
    at = int(input("Arrival Time: "))
    bt = int(input("Burst Time: "))
    processlist[f"P{i+1}"] = [at, bt]

finished = start_T(processlist)
print(finished)

