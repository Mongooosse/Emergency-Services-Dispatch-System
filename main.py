"IMPORTING/EXPORTING CSV FILES INTO PYTHON AND ASSIGNING GLOBAL VARIABLES"
import csv

path1 = "INPUT WHERE THE CSVS ARE"

#{'Call ID' : , 'Location' : , 'Call Type'}

with open(path1 + "/calls.csv" , newline='') as callfile:
    rows = csv.reader(callfile, delimiter=',')
    calls = []
    for row  in rows:
        calls.append({'Call ID' : row[0], 'Location' : row[1] , 'Call Type' : row[2]})
    calls.pop(0)

#Call Type,Priority
#End result = [[Priority 1 Calls] , [Priority 2 Calls] , [Priority 3 Calls]]

with open(path1 + "/call_priority.csv" , newline='') as callfile:
    rows = csv.reader(callfile, delimiter=',')
    callPriorities = []
    for row  in rows:
        callPriorities.append({'Call Type' : row[0], 'Priority' : row[1]})
    callPriorities.pop(0)

    finalPriorities = []
    for PriorityNumber in range(1,4):
        currentPriorityNumber = []
        for callPriority in callPriorities:
            if callPriority["Priority"] == str(PriorityNumber):
                currentPriorityNumber += [callPriority["Call Type"]]
        finalPriorities += [currentPriorityNumber]
    finalFinalPriorities = {}
    count = 1
    for priority in finalPriorities:
        finalFinalPriorities[count] = finalPriorities[count - 1]
        count += 1


#Ambulance Number,Staging Location

with open(path1 + "/ambulance.csv" , newline='') as ambulance:
    rows = csv.reader(ambulance, delimiter=',')
    ambulanceAndLocations = []
    for row in rows:
        ambulanceAndLocations.append({"Ambulance Number" : row[0],"Staging Location" : row[1]})
    ambulanceAndLocations.pop(0)

#Start,End,Distance,Travel Time,Traffic Delay

with open(path1 + "/location_network.csv" , newline='') as locationNetworkFile:
    rows = csv.reader(locationNetworkFile, delimiter=',')
    locationNetwork = []
    for row in rows:
        locationNetwork.append({"Start" : row[0], "End" : row[1] , "Distance" : row[2], "Travel Time" : row[3], "Traffic Delay" : row[4]})
    
    locationNetwork.pop(0)

path = path1 + "/log/ambulance_call_log.csv"



"HIGHEST PRIORITY CALLS AND IN ORDER WHICH THEY WERE RECEIVED IN"

#Taking the priority number and appending them to an empty list 
# then taking the next priority number and appending that to the list
def highestPriorityCallsAndOrder():
    sortedCalls = []
    count = 0
    for key in finalFinalPriorities:
        output = list(filter(lambda call : call["Call Type"] in finalFinalPriorities[key], calls))
        sortedCalls += output
    return sortedCalls
    
"DETERMING FASTEST ROUTE TO THE CALL FOR ALL AMBLUANCE FROM THEIR STAGING LOCATION "
"APPLY DELAY TIMES AND SELECT THE AMBULANCE WITH THE FASTEST TIME TO THE CALL LOCATION"


#{STAGING LOCATION TO LOCATION , TIME TRAVELED}

def ambulancePaths1(filtered):
    availableAmbulance = []
    for ambulance in ambulanceAndLocations:
        filteredHarder = list(filter(lambda x : ambulance["Staging Location"] == x["Start"] , filtered))
        for elem in filteredHarder:
            elem["Ambulance Number"] = ambulance["Ambulance Number"]
            availableAmbulance += [elem] 
    return availableAmbulance

def totalTime(ambulancePaths):
    return round(float(ambulancePaths["Travel Time"]) + float(ambulancePaths["Traffic Delay"]),2)

def findingClosestAmbulance(call):
    filtered = list(filter(lambda x : x["End"] == call["Location"], locationNetwork))
    possibleAmbulancespaths = ambulancePaths1(filtered)
    fastestTime = float("inf")
    selectedAmbulance = None
    for ambulancePaths in possibleAmbulancespaths:
        TimeTotal = totalTime(ambulancePaths)
        if fastestTime > TimeTotal:
            fastestTime = TimeTotal
            selectedAmbulance = ambulancePaths["Ambulance Number"]
    return fastestTime, selectedAmbulance

"UPDATING A DISPATCH RECORD"

def appendtoDispatchRecord(dispatchRecord):
    logEntry = ''
    path = path1 + "/ambulance_call_log.csv"
    for key in dispatchRecord:
        if logEntry == '':
            logEntry = key + "=" + str(dispatchRecord[key])
        else:
            logEntry += ',' + key + "=" + str(dispatchRecord[key])
    with open(path, 'a') as logFile:
        logFile.write(logEntry + "\n")
    return

def dispatchRecord():
    sortedCalls = highestPriorityCallsAndOrder()
    dispatchRecord = {"Call ID" : '' , "Call Type": '' , "Call Location" : '', 
                      "Selected Ambulance" : '' , "Route to Call Location" : '' , "Time to The Call Location" :0 }
    
    for call in sortedCalls:
        Time, ambulance = findingClosestAmbulance(call)
        for key in call:
            if key in dispatchRecord:
                dispatchRecord[key] = call[key]
        dispatchRecord["Call Location"] = call["Location"]
        dispatchRecord["Selected Ambulance"] = ambulance
        dispatchRecord["Route to Call Location"] = ambulanceAndLocations[int(ambulance[-1]) - 1]["Staging Location"] + " to " + dispatchRecord["Call Location"]
        dispatchRecord["Time to The Call Location"] = float(Time)
        appendtoDispatchRecord(dispatchRecord)
        #ambulanceCallLog.csv.append(dispatchRecord)
    return
    
dispatchRecord()