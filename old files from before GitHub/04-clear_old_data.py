import json
import os


# =====================
# FILE SETTINGS
# =====================
SAVE_FILE = "save_state.json"



# =====================
# CLEAR SAVE PROMPT
# =====================
while True:
    choice = input("Clear old save data? (yes/no): ").lower()

    if choice == "yes":
        if os.path.exists(SAVE_FILE):
            os.remove(SAVE_FILE)
            print("🗑️ Save data cleared.")
        else:
            print("ℹ️ No save file to clear.")
        break

    elif choice == "no":
        print("Keeping existing save data.")
        break

    else:
        print("Please type 'yes' or 'no'.")





# =====================
# LOAD STATE
# =====================
def load_state():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as file:
            data = json.load(file)
        print("✅ Loaded saved state.")
        return data["world"], data["resources"]
    else:
        print("⚠️ No save file found. Starting fresh.")
        world = [
            ["Grass", "Grass", "Grass"],
            ["Grass", "Grass", "Grass"],
            ["Grass", "Grass", "Grass"]
        ]
        resources = {
            "Grass": 0,
            "Wood": 0
        }
        return world, resources

# =====================
# SAVE STATE
# =====================
def save_state(world, resources):
    data = {
        "world": world,
        "resources": resources
    }
    with open(SAVE_FILE, "w") as file:
        json.dump(data, file, indent=4)
    print(f"💾 State saved to {os.path.abspath(SAVE_FILE)}")

# =====================
# ACTIONS
# =====================
def harvest(entity, resources):
    resources[entity] += 1
    print(f"Harvested {entity}")

def plant(entity):
    print(f"Planting {entity}")
    return entity

# ==============================
# ONE WORLD TICK
# ==============================
def run_world_tick(world, resources):
    for row in range(len(world)):
        for col in range(len(world[row])):
            current = world[row][col]
            print(f"Spot ({row},{col}): {current}")

            if current == "Grass":
                harvest("Grass", resources)
                world[row][col] = plant("Tree")
            else:
                harvest("Wood", resources)
                world[row][col] = plant("Grass")

# =====================
# MAIN PROGRAM
# =====================
world, resources = load_state()

mode = input("Enable autorun mode? (yes/no): ").lower()

if mode == "yes":
    days = int(input("How many cycles must this run? "))

    for day in range(days):
        print(f"\n--- Cycle {day + 1} ---")
        run_world_tick(world, resources)

        print("\nWorld State:")
        for row in world:
            print(row)

        print("\nResources:")
        for key, value in resources.items():
            print(f"{key}: {value}")

    # 🔒 Final save after autorun completes
    save_state(world, resources)

else:
    while True:
        print("\nRunning simulation")
        run_world_tick(world, resources)

        print("\nWorld State:")
        for row in world:
            print(row)

        print("\nResources:")
        for key, value in resources.items():
            print(f"{key}: {value}")

        save_state(world, resources)

        choice = input("\nRun again? (yes/no): ").lower()
        if choice != "yes":
            print("Exiting Program")
            break

input("\nPress Enter to exit...")