##################################################################################
######################                                      ######################
######################       MRESO Next Buses Schedule      ######################
######################   BY Antqu (@antlevrai) ft ChatGPT   ######################
######################                                      ######################
##################################################################################

import requests
from datetime import datetime
import time
import os
import msvcrt
from collections import defaultdict

###########################################################################################################################################################
###################### CLUSTER Code est le Code referenciel de la station, envoie moi un MP pour que je te donne le code que tu veux ######################
###########################################################################################################################################################
CLUSTER_CODE = "SEM:GENGARES"
URL = f"https://data.mobilites-m.fr/api/routers/default/index/clusters/{CLUSTER_CODE}/stoptimes"

headers = {
    "origin": "mon_appli"
}

####################################################################
###################### Ici tu mets tes lignes ######################
####################################################################
LINES_WANTED = ["A", "D", "C1", "C11", "C12", "C13", "C14", "84", "86", "X08", "T40", "T50", "T51", "T60", "T62", "T64", "T65", "T75", "T83", "T90", "T91", "T92", "T95", "N93"]

FORCE_TEST_ZERO = False
buffer = ""

WIDTH = 65


def get_bus_times():
    response = requests.get(URL, headers=headers)

    if response.status_code != 200:
        return []

    data = response.json()
    now = datetime.now()
    buses = []

    for cluster in data:
        line = cluster["pattern"]["id"].split(":")[1]

        if line not in LINES_WANTED:
            continue

        direction = cluster["pattern"]["lastStopName"]

        for stoptime in cluster["times"]:
            realtime = stoptime.get("realtimeArrival") or stoptime.get("scheduledArrival")
            service_day = stoptime["serviceDay"]

            timestamp = service_day + realtime
            departure = datetime.fromtimestamp(timestamp)

            minutes = int((departure - now).total_seconds() / 60)

            if minutes >= 0:
                buses.append({
                    "line": line,
                    "direction": direction,
                    "minutes": minutes,
                    "departure": departure
                })

    buses.sort(key=lambda x: x["minutes"])

    grouped = defaultdict(list)
    for bus in buses:
        key = (bus["line"], bus["direction"])
        grouped[key].append(bus)

    result = []

    for (line, direction), times in grouped.items():
        times.sort(key=lambda x: x["minutes"])

        first = times[0] if len(times) > 0 else None
        second = times[1] if len(times) > 1 else None

        result.append({
            "line": line,
            "direction": direction,
            "first": first,
            "second": second
        })

    global FORCE_TEST_ZERO
    if FORCE_TEST_ZERO and result:
        result[0]["first"]["minutes"] = 0

    return result


def format_passage(bus, blink):
    if not bus:
        return ""

    if bus["minutes"] <= 0:
        return "0" if blink else " "

    if bus["minutes"] > 30:
        return bus["departure"].strftime("%H:%M")
    else:
        return f"{bus['minutes']} min"


def draw_static_frame(row_count):
    os.system("cls" if os.name == "nt" else "clear")

    now_local = datetime.now()
    current_time = now_local.strftime("%H:%M")

    title = "GRENOBLE - GARES"
    space = WIDTH - len(title) - len(current_time) - 2

    print("╔" + "═" * WIDTH + "╗")
    print(f"║ {title}{' ' * space}{current_time} ║")
    print("╠" + "═" * WIDTH + "╣")

    print(f"║ {'Ligne':<5}│ {'Destination':<28}│ {'1er passage':^12}│ {'2eme passage':^12} ║")
    print("╠" + "═" * WIDTH + "╣")

    print("\033[s", end="")

    for _ in range(row_count):
        print("║" + " " * WIDTH + "║")

    print("╚" + "═" * WIDTH + "╝")


def update_lines(grouped_buses, blink):
    print("\033[u", end="")

    for row in grouped_buses:
        line = row["line"]
        direction = row["direction"]

        if len(direction) > 28:
            direction = direction[:25] + "..."

        t1 = format_passage(row["first"], blink)
        t2 = format_passage(row["second"], blink)

        print("\033[K", end="")
        print(f"║ {line:<5}│ {direction:<28}│ {t1:^12}│ {t2:^12} ║")


def check_input():
    global FORCE_TEST_ZERO, buffer

    while msvcrt.kbhit():
        char = msvcrt.getwch()

        if char == "\r":
            cmd = buffer.strip()

            if cmd == "test0":
                FORCE_TEST_ZERO = True
            elif cmd == "reset":
                FORCE_TEST_ZERO = False

            buffer = ""
        elif char == "\b":
            buffer = buffer[:-1]
        else:
            buffer += char


def main():
    blink = True
    buses = []
    last_fetch = 0

    draw_static_frame(0)

    while True:
        now = time.time()

        if now - last_fetch > 30:
            buses = get_bus_times()
            last_fetch = now
            draw_static_frame(len(buses))

        check_input()

        has_zero = any(
            (row["first"] and row["first"]["minutes"] <= 0) or
            (row["second"] and row["second"]["minutes"] <= 0)
            for row in buses
        )

        update_lines(buses, blink)

        if has_zero:
            blink = not blink
            time.sleep(1)
        else:
            blink = True
            time.sleep(30)


if __name__ == "__main__":
    main()