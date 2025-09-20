# <!DOCTYPE SHORTEST JOB FIRST>
# needed to add: exception catchers (maybe)

def SJF(processes):
    # Creates split dictionaries for arrival times and burst times (sorts them as well)
    arrival_times = {key: value[0] for key, value in sorted(processes.items(), key=lambda item: item[1][0])}
    burst_times = {key: value[1] for key, value in sorted(processes.items(), key=lambda item: item[1][1])}

    # Initializes dictionaries and variables
    waiting_times = {key: 0 for key in processes.keys()}    
    turnaround_times = {key: 0 for key in processes.keys()}
    idle_times = {}
    waitlist = []
    current_process = "NONE"
    process_time = 0
    burst_total = 0
    for value in burst_times.values():
        burst_total += value

    # gantt chart format : Process_ID: [start time, end time]
    gantt_chart = {key: [] for key in processes.keys()}
    start_time = 0
    need_shorthair_polsci_slash_arki_chinita_gf = True
    while need_shorthair_polsci_slash_arki_chinita_gf:
        # checks for process arrivals
        for key, value in arrival_times.items():
            if value == process_time:
                if current_process == "NONE":
                    current_process = key
                    start_time = process_time
                else: 
                    waitlist.append(key)

        # increments and decrements
        process_time += 1
        if current_process != "NONE":
            burst_times[current_process] -= 1
            turnaround_times[current_process] += 1
            for process in waitlist:
                waiting_times[process] += 1
                turnaround_times[process] += 1

        # checks if current process is finished and adds new running process
        if current_process != "NONE" and burst_times[current_process] == 0:
            end_time = process_time
            gantt_chart[current_process].append([start_time, end_time])
            if len(waitlist) > 0:
                current_process = waitlist[0]
                start_time = process_time
                for process in waitlist:
                    if burst_times[current_process] > burst_times[process]:
                        current_process = process
                waitlist.remove(current_process)
            else: 
                current_process = "NONE"
                start_time = process_time
        elif current_process == "NONE":
            if process_time != start_time: 
                idle_times[start_time] = [start_time, process_time]


        for value in burst_times.values():
            burst_total += value
        if burst_total == 0:
            break
        else: 
            burst_total = 0

    if len(idle_times) > 0:
        gantt_chart['IDLE'] = []
        for values in idle_times.values():
            gantt_chart['IDLE'].append(values)

    print(f"\nWaiting times: {waiting_times}")
    print(f"\nTurnaround times: {turnaround_times}\n")
    return gantt_chart


processlist = {}
n = int(input("Number of processes: "))
for i in range(n):
    print()
    at = int(input(f"P{i+1} Arrival Time: "))
    bt = int(input(f"P{i+1} Burst Time: "))
    processlist[f"P{i+1}"] = [at, bt]
print(processlist)

finished = SJF(processlist)
print(f"GANTT CHART: {finished}\n")
print(processlist)