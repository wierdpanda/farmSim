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

def plant(entity):
    return entity

# ==============================
# ONE WORLD TICK
# ==============================
def run_world_tick(world, resources, batch_resources=None, verbose=False):
    for row in range(len(world)):
        for col in range(len(world[row])):
            current = world[row][col]
            if current == "Grass":
                # Add to cumulative total
                resources["Grass"] += 1
                # Add to batch total if batch_resources provided
                if batch_resources is not None:
                    batch_resources["Grass"] += 1
                world[row][col] = plant("Tree")
                if verbose:
                    print(f"Spot ({row},{col}): Grass")
                    print("Harvested Grass")
                    print("Planting Tree")
            else:
                resources["Wood"] += 1
                if batch_resources is not None:
                    batch_resources["Wood"] += 1
                world[row][col] = plant("Grass")
                if verbose:
                    print(f"Spot ({row},{col}): Tree")
                    print("Harvested Wood")
                    print("Planting Grass")

# =====================
# PRINT STATUS
# =====================
def print_status(world, resources, header=None):
    if header:
        print(header)
    print("\nWorld State:")
    for row in world:
        print(row)
    print("\nResources:")
    for key, value in resources.items():
        print(f"{key}: {value}")

# =====================
# MAIN PROGRAM
# =====================
world, resources = load_state()

mode = input("Enable autorun mode? (yes/no): ").lower()

if mode == "yes":
    total_cycles = int(input("How many cycles must this run? "))
    batch_size = 5
    batch_resources = {"Grass": 0, "Wood": 0}

    cycle = 1
    while cycle <= total_cycles:
        # Determine current batch size (handles leftover cycles)
        current_batch_size = min(batch_size, total_cycles - cycle + 1)

        # Save start of batch for correct summary
        start_cycle = cycle

        # Run current batch silently, updating both cumulative and batch totals
        for _ in range(current_batch_size):
            run_world_tick(world, resources, batch_resources=batch_resources, verbose=False)
            cycle += 1

        # End of batch summary
        end_cycle = cycle - 1
        print_status(world, batch_resources, header=f"--- Summary of cycles {start_cycle} to {end_cycle} ---")

        # Reset batch counters for next batch
        batch_resources = {"Grass": 0, "Wood": 0}

    # 🔒 Final save after all cycles
    save_state(world, resources)

    # ✅ Print total cumulative resources
    print("\n--- Total resources after all cycles ---")
    print(f"Grass: {resources['Grass']}")
    print(f"Wood: {resources['Wood']}")

else:
    while True:
        print("\nRunning simulation")
        run_world_tick(world, resources, verbose=True)

        print_status(world, resources)

        choice = input("\nRun again? (yes/no): ").lower()
        if choice != "yes":
            save_state(world, resources)
            print("Exiting Program")
            break

input("\nPress Enter to exit...")
