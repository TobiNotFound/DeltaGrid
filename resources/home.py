import sys

try:
    from datetime import datetime
    from resources.racelist import get_race_info
    from resources.driverstanding import get_driver_info
    from resources.constanding import get_cons_info
except:
    print("\n" + "=" * 75)
    print("  Error importing modules. Please ensure all required files are present.")
    print("=" * 75)
    sys.exit(1)


race_info = get_race_info()
driver_info = get_driver_info()
cons_info = get_cons_info()

if "error" in (race_info, driver_info, cons_info):
    print("\n" + "=" * 81)
    print("  Error fetching data. Please check your internet connection or the API status.")
    print("=" * 81)
    sys.exit(1)

for race in race_info:
    if race["race_dt"] > datetime.now():
        next_race = race
        break


def get_time(prompt):
    return next_race[prompt].strftime("%I:%M %p")


def get_day(prompt):
    return next_race[prompt].strftime("%a")


def home_screen():

    print("\n" + "=" * 68)
    print(f"{"🏆  DELTAGRID F1":>16}")
    print("=" * 68 + "\n")

    print(f"  🧭 NEXT RACE   : {next_race["name"]}")
    print(
        f"  🗓️  DATES {":":>7} {next_race["fp1_dt"].strftime('%b %d')} - {next_race["race_dt"].strftime('%b %d')}\n"
    )

    print(f"{"  ⏱️  SESSION SCHEDULE":>14}")

    print(f"{get_time("fp1_dt"):>12} | {get_day("fp1_dt")} | Free Practice 1")
    if next_race["is_sprint"]:
        print(
            f"{get_time("sprint_quali_dt"):>12} | {get_day("sprint_quali_dt")} | Sprint Qualifying"
        )
        print(f"{get_time("sprint_dt"):>12} | {get_day("sprint_dt")} | Sprint Race")
    else:
        print(f"{get_time("fp2_dt"):>12} | {get_day("fp2_dt")} | Free Practice 2")
        print(f"{get_time("fp3_dt"):>12} | {get_day("fp3_dt")} | Free Practice 3")
    print(f"{get_time("quali_dt"):>12} | {get_day("quali_dt")} | Qualifying")
    print(f"{get_time("race_dt"):>12} | {get_day("race_dt")} | Grand Prix Race\n")

    emojis = ["🥇", "🥈", "🥉"]

    print(f"{"  🏆 TOP 3 CHAMPIONSHIP LEADERS":>14}")
    count = 0
    for driver in driver_info[:3]:
        print(
            f"   {emojis[count]} #{int(driver["num"]):02d} | {driver["name"]:<15} | {driver["constructor"]:<10} | {driver["points"]} pts"
        )
        count += 1

    print(f"\n{"  🛡️  CONSTRUCTOR LEADERS":>14}")
    count = 0
    for cons in cons_info[:3]:
        print(f"   {emojis[count]} {cons["name"]:<10} | {cons["points"]} pts")
        count += 1


