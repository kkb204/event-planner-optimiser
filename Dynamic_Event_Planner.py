import time #library to track execution time

#Algo for the event scheduler, the two parameters for the subroutine will need to come from the input text files
def dynamicEventSchedule(events, timeLimit):

    #events:
    #A list of lists holding the info of the events
    #Each nested list holds the following info on a single event in the following order:
    #(name (name of the event), timeCost (how long the event takes), value (the enjoyment value of the event), moneyCost (actual price of the event))

    #timeLimit:
    #The time budget/limit

    #Building the table 
    #Each row allows another event to be used in the schedule
    #Each coloumn will represent a diffrent time budget
    table = []
    for i in range(len(events) + 1): #Makes a row for each event and for the case of zero events
        row = []
        for hours in range(timeLimit + 1): #Makes a coloumn for each hour in the time limit plus zero
            row.append(0) #Filling every cell with 0 to start
        table.append(row)

    #Filling in the table row by row
    for i in range(1, len(events) + 1): #Starting at the second row as the first row will always be all zeros
        name, timeCost, value, moneyCost = events[i - 1] #Getting the info of this rows event
        for hours in range(timeLimit + 1): #Fillng in each cell in the row
            if timeCost <= hours: #Checking if the event can be added with this coloumns time budget
                if (table[i - 1][hours - timeCost] + value) >= table[i-1][hours]: #does the value of this rows event plus the value of the last best value using the left over time budget exceed the value held in the cell above
                    table[i][hours] = (table[i - 1][hours - timeCost] + value) #If place the new value in the cell
                elif (table[i - 1][hours - timeCost] + value) < table[i-1][hours]:
                    table[i][hours] = table[i - 1][hours] #If not carry down the last value
            else: #This rows event cannot be added with the cells time budget
                table[i][hours] = table[i-1][hours] #carry down the value in the cell  above
    
    tempTimeLimit = timeLimit 
    selectedEvents = []

    #Backtracking through table to find which events have been selected
    for i in range(len(events), 0, -1): #Starting at the bottom right cell of the table
        if table[i][tempTimeLimit] != table[i - 1][tempTimeLimit]: #Current cell != to above cell means event has been added to schedule
            name, timeCost, value, moneyCost = events[i - 1] #Event that has been added
            selectedEvents.append(events[i - 1])
            tempTimeLimit -= timeCost

    return table[len(events)][timeLimit], selectedEvents #Return best enjoyment value and selected events

# Open the test file 
inputFile = open("input_small.txt", "r")
temp = []
testEvents = []

# Remove whitespace from each line
for line in inputFile:
    line = line.strip()
    temp.append(line)

# Remove the first line of the file (number of activities)
temp.pop(0)
# Access the constraints from the second line of the file 
constraints = temp.pop(0).split()
testTimeLimit = int(constraints[0])
budget = int(constraints[1])

# Split the list of events into a list of lists 
for event in temp:
    eventList = event.split()
    eventList = [eventList[0], int(eventList[1]), int(eventList[2]), int(eventList[3])]
    testEvents.append(eventList)

# Running + output
startTime = time.perf_counter() #Tracking execution time
test1, test2 = dynamicEventSchedule(testEvents, testTimeLimit)
endTime = time.perf_counter()
finalTime = endTime - startTime

print("Input File: input_small.txt")
print("Available Time: ", testTimeLimit)
print("Available Budget: ", budget)
print("--- DYNAMIC PROGRAMMING ALGO ---")
# The function will output 0 for enjoyment and selected events, if there is no solution
if test1 == 0 or len(test2) == 0:
    print("No feasible solution exists within the given constraints.")
else:
    print("Selected activities:")
    totalCost = 0 #Actual total cost of all events
    totalTime = 0 #total time of all events
    for i in test2:
        totalCost += i[-1]
        totalTime += i[1]
        print(f"   --{i[0]} ({i[1]} Hours, £{i[3]}, enjoyment {i[2]})")
    print(f"Total enjoyment: {test1}")
    print(f"Total time used: {totalTime} Hours")
    print(f"Total cost: £{totalCost}")

print(f"Total execution time: {finalTime} seconds")