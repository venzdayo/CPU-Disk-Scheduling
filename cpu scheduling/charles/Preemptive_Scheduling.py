process = {"Process_1": [0, 4, 4], "Process_2": [2, 10, 2], "Process_3": [4, 2, 1], "Process_4": [6, 20, 3], "Process_5": [8, 2, 5]}

def generating_Gantt_Chart(listOfProcess):
    gantt_Chart = {}
    memory_Queue = []
    sequence_Of_Process = []
    temp_List = []
    et_list = []


    current_process = None
    first_appearance = None
    
    current_time = 0

    sortedProcess = dict(sorted(listOfProcess.items(),key=lambda item: item[1][0])) #Sorting the processes base on the Arrival time of the processes (Lowest to highest arrival time)

    for value in sortedProcess.values():
        startTime = value[0] #Arrival Time
        first_burst = value[1] #Assigning the burst time of the first process as the startTime
        break
    print(f'Start Time -> {startTime}')
    print(f'First Burst -> {first_burst}')

    print(f'Current items in the process -> {sortedProcess}\n')
    print(f'Item being add in the Memory Queue -> {(list(next(iter(sortedProcess.items()))))}\n')
    memory_Queue.append((list(next(iter(sortedProcess.items()))))) #Adding the lesser arrival time in the Memory Queue
    print(f'Current Item/s in Memory Queue -> {memory_Queue}\n')
    print(f'Process being remove in the process -> {next(iter(sortedProcess))}\n')
    del sortedProcess[f"{next(iter(sortedProcess))}"] #Item to be remove in the list of process
    print(f'Items in the process after deletion -> {sortedProcess}\n')

    while sortedProcess or memory_Queue:
        print(f'\nLoop -> {current_time}')
        sequence_Of_Process.append([memory_Queue[0][0], current_time])
        for key, val in sortedProcess.items():
            if (val[0] == current_time):
                print(f'Process to be addded in the memery Queue {key} {val}\n')
                memory_Queue.append(list((key, val, current_time)))
                sortedProcess.pop(key)
                print(f'Current Items in the process -> {sortedProcess}\n')
                break
        
        memory_Queue = sorted(memory_Queue, key=lambda index:index[1][2])

        if(memory_Queue[0][1][1] == 0):
            memory_Queue.pop(0)

        if len(memory_Queue) != 0:
            memory_Queue[0][1][1] -= 1
        else:
            pass
        current_time+=1
        print(f'Current Items in the memory Queue -> {memory_Queue}')

    for item in sequence_Of_Process:
        process, _ = item
        if process != current_process:
            if current_process is not None and current_process not in temp_List:
                temp_List.append([current_process, first_appearance, last_appearance])
            current_process = process
            first_appearance = item[1]
        last_appearance = item[1]
    # Add the last process entry
    if current_process is not None:
        temp_List.append([current_process, first_appearance, last_appearance])

    print(f'\nGantt -> {sequence_Of_Process}')
    print(f'\nThe Real Nigga -> {gantt_Chart}')
    print(f'\nThe Final -> {temp_List}')

generating_Gantt_Chart(process)