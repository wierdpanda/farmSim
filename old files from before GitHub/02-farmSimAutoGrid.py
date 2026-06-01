# =====================
# RESOURCE COUNTERS
# =====================
Grass_Count = 0
Wood_Count = 0

# =====================
# WORLD STATE (3x3 grid)
# =====================
world = [
    ["Grass", "Grass", "Grass"],
    ["Grass", "Grass", "Grass"],
    ["Grass", "Grass", "Grass"]
]

# =====================
# ACTIONS
# =====================


def harvest(entity):
    print(f"Harvesting {entity}")


def plant(entity):
    print(f"Planting {entity}")
    return entity

# ==============================
# ONE WORLD TICK (one day)
# ==============================


def run_World_Tick(world):
    global Grass_Count, Wood_Count

    for row in range(len(world)):
        for col in range(len(world[row])):
            print(f"Spot ({row},{col}): {world[row][col]}")

            if world[row][col] == "Grass":
                Grass_Count += 1
                world[row][col] = plant("Tree")
            else:
                Wood_Count += 1
                world[row][col] = plant("Grass")


# =====================
# MAIN PROGRAM
# =====================
mode = input("Enable autorun mode? (yes/no): ").lower()

if mode == "yes":
    days = int(input("How many days must this automate? "))

    for day in range(days):
        print(f"\n--- Day {day + 1} ---")
        run_World_Tick(world)

        print("\nWorld State:")
        for row in world:
            print(row)

        print(f"Grass: {Grass_Count}")
        print(f"Wood: {Wood_Count}")

else:
    while True:
        print("\nRunning world script")
        run_World_Tick(world)

        print("\nWorld State:")
        for row in world:
            print(row)

        print(f"Grass: {Grass_Count}")
        print(f"Wood: {Wood_Count}")

        choice = input("\nRun again? (yes/no): ").lower()
        if choice != "yes":
            print("Exiting Program")
            break

# Keep terminal open
input("\nPress Enter to exit...")
