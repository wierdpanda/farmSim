# ========≈============
# RESOURCE COUNTERS
# =====================
Grass_Count = 0
Wood_Count = 0
# =====================
# RESOURCE COUNTERS
# =====================
Grass_Count = 0
Wood_Count = 0


# =====================
# WORLD STATE
# =====================
world =["Grass", "Grass", "Grass"] #Row1
    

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

    for i in range(len(world)):
        print(f"Spot {i}: {world[i]}")

        if world[i] == "Grass":
            Grass_Count += 1
            world[i] = plant("Tree")
        else:
            Wood_Count += 1
            world[i] = plant("Grass")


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
        print(world)
        print(f"Grass: {Grass_Count}")
        print(f"Wood: {Wood_Count}")

else:
    while True:
        print("\nRunning world script")

        # ✅ RUN ONE DAY MANUALLY
        run_World_Tick(world)

        print("\nWorld State:")
        print(world)
        print(f"Grass: {Grass_Count}")
        print(f"Wood: {Wood_Count}")

        choice = input("\nRun again? (yes/no): ").lower()

        if choice != "yes":
            print("Exiting Program")
            break
input("\nPress Enter to exit...")
#if world[i] == "Grass":
       # harvest(world[i])
        #Grass_Count += 1
       # world[i] = plant("Tree")
#elif world[i] == "Tree":
       # harvest("Tree")
       # Wood_Count += 1
       # world[i] = plant("Grass")
