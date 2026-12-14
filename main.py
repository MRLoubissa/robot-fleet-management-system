   
          #MY FIRST ROBOTICS PROJECT - ROBOT_FLEET8MANAGEMENT

#Uses Python, CSV and Excel 
#Manage and monitor a fleet of 10 autonomous robots
#Analyze their performance 
#Identify robots requiring maintenance




# IMPORT CSV
fichier = open("robots.csv", "r")
next(fichier)
robots_csv = []
for ligne in fichier:
    ligne = ligne.strip()
    colonnes = ligne.split(";")
    if len(colonnes) < 4:
        continue
    robot = {
        "name": colonnes[0],
        "battery": int(colonnes[1]),
        "distance": int(colonnes[2]),
        "hours": int(colonnes[3])
}
    robots_csv.append(robot)
fichier.close()
print(robots_csv)
robots = robots_csv




#RULES OF ROBOTS
for robot in robots:
    if robot["battery"] < 20:
        print("Battery low: ", robot["name"], robot["battery"])
    elif 20 <= robot["battery"] <= 40:
        print("Warning:", robot["name"], robot["battery"])
    else:
        print("Operational: ", robot["name"], robot["battery"])




#AVERAGE BATTERIES LIFE CALCULATION
batteries = []
for robot in robots:
    batteries.append(robot["battery"])

total_batteries = 0
for batterie in batteries:   
    total_batteries = total_batteries + batterie
average_batteries = total_batteries / len(batteries)
print("Average of batteries: ", average_batteries)

#AVERAGE DISTANCES LIFE CALCULATION
distances = []
for robot in robots:
    distances.append(robot["distance"])

total_distances = 0
for distance in distances:
    total_distances = total_distances + distance
average_distance = total_distances / len(distances)
print("Average of distances: ", average_distance)

#CALCULATE TOTAL DISTANCE
distances = []
for robot in robots:
    distances.append(robot["distance"])
total = 0
for distance in distances:
    total = total + distance
print("The total distance is: ", total)

#MINIMUM BATTERY
minimum = min(batteries)
print("Battery minimum: ", minimum)

#MAXIMUM BATTERY
maximum = max(batteries)
print("Battery maximal: ", maximum)

#TOTAL OF ROBOTS
number = len(robots)
print("Total of robots: ", number)

#EMERGENCY ROBOTS
counter = 0
for robot in robots:
    if robot["battery"] < 20:
        counter = counter + 1
print("Number of robots on alert: ", counter)




#REUSABLE FUNCTIONS
def display_robot(robot):
    print(robot["name"])
    print(robot["battery"])
    print(robot["distance"])
for robot in robots:
    display_robot(robot)


def check_robots(robots):
    for robot in robots:
        if robot["battery"] < 20:
            print(robot["name"], robot["battery"])
check_robots(robots)


def average_battery(robots):
    total = 0
    for robot in robots:
        total = total + robot["battery"]
    average = total / len(robots)
    return average
results = average_battery(robots)
print(results)


def total_distance(robots):
    total = 0
    for robot in robots:
        total = total + robot["distance"]
    return total
results = total_distance(robots)
print(results)


def lowest_battery(robots):
    batteries = []
    for robot in robots:
        batteries.append(robot["battery"])
    minimum = min(batteries)
    for robot in robots:
        if robot["battery"] == minimum:
            return robot
result = lowest_battery(robots)
print(result["name"], result["battery"])


def highest_battery(robots):
    batteries = []
    for robot in robots:
        batteries.append(robot["battery"])
    maximum = max(batteries)
    for robot in robots:
        if robot["battery"] == maximum:
            return robot
results = highest_battery(robots)
print(results["name"], results["battery"])




#START-UP AUTHORISATION
operating_system = True
for robot in robots:
    if robot["battery"] > 30 and operating_system == True:
        print(robot["name"], "Start authorized")
    else:
        print(robot["name"], "Start failed")


#ANOMALY DETECTION
operating_system = True
for robot in robots:
    if robot["battery"] < 20 or not operating_system:
      print(robot["name"], "Anomaly detected")


#BATERY LEVEL MONITORING 
battery = 100
while battery > 20:
    print("Battery level: ", battery)
    battery = battery - 10
print("Battery alert")




# EXPORT CSV
fichier = open("resultats_robots.csv", "w")
fichier.write("name;battery;distance;hours;state\n")
for robot in robots_csv:
    if robot["battery"] < 20:
        state = "ALERT"
    elif robot["battery"] <= 40:
        state = "WARNING"
    else:
        state = "OPERATIONAL"
    fichier.write(
robot["name"] + ";" +
str(robot["battery"]) + ";" +
str(robot["distance"]) + ";" +
str(robot["hours"]) + ";" +
state + "\n"
)
fichier.close()








