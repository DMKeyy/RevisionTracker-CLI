import json
import os
import sys
from datetime import datetime

DATA_FILE = "revision_data.json"

# Initial data extracted from the exam schedule
DEFAULT_DATA = {
    "modules": {
        "COMPIL": {"date": "06/01/2026", "chapitre_total": 3, "chapitre_done": 0, "td_total": 3, "td_done": 0},
        "PLD": {"date": "08/01/2026", "chapitre_total": 5, "chapitre_done": 0, "td_total": 1, "td_done": 0},
        "ADMBDD": {"date": "11/01/2026", "chapitre_total": 4, "chapitre_done": 0, "td_total": 2, "td_done": 0},
        "ANAL NUM1": {"date": "14/01/2026", "chapitre_total": 3, "chapitre_done": 0, "td_total": 2, "td_done": 0},
        "GL": {"date": "17/01/2026", "chapitre_total": 10, "chapitre_done": 0, "td_total": 8, "td_done": 0},
        "FIA": {"date": "19/01/2026", "chapitre_total": 4, "chapitre_done": 0, "td_total": 0, "td_done": 0},
        "JeuVid": {"date": "20/01/2026", "chapitre_total": 3, "chapitre_done": 0, "td_total": 0, "td_done": 0},
    }
}

def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA
    
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            # Migration: cours -> chapitre
            for module in data.get("modules", {}).values():
                if "cours_total" in module:
                    module["chapitre_total"] = module.pop("cours_total")
                if "cours_done" in module:
                    module["chapitre_done"] = module.pop("cours_done")
            return data
    except json.JSONDecodeError:
        print("Error reading data file. Starting with default data.")
        return DEFAULT_DATA

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print("==========================================")
    print("      EXAM REVISION TRACKER (ING3 IA)     ")
    print("==========================================")

def main():
    data = load_data()
    
    while True:
        clear_screen()
        print_header()
        print("\n1. Show Status")
        print("2. Update Progress")
        print("3. Configure Module (Set Totals)")
        print("4. Exit")
        
        choice = input("\nSelect an option (1-4): ")
        
        if choice == '1':
            show_status(data)
        elif choice == '2':
            update_progress(data)
        elif choice == '3':
            configure_module(data)
        elif choice == '4':
            print("Good luck with your exams!")
            sys.exit()
        else:
            input("Invalid option. Press Enter to try again...")

def get_days_remaining(date_str):
    try:
        exam_date = datetime.strptime(date_str, "%d/%m/%Y")
        today = datetime.now()
        delta = exam_date - today
        return delta.days + 1
    except ValueError:
        return "?"

def draw_progress_bar(current, total, length=20):
    if total == 0:
        return f"[N/A] (0/0)"
    
    percent = min(100, int((current / total) * 100))
    filled_length = int(length * current // total)
    filled_length = min(length, filled_length) # Ensure we don't exceed length
    
    bar = '█' * filled_length + '-' * (length - filled_length)
    return f"[{bar}] {percent}% ({current}/{total})"

def show_status(data):
    clear_screen()
    print_header()
    print("\n--- Current Status ---")
    
    # Sort modules by date
    sorted_modules = sorted(data["modules"].items(), key=lambda x: datetime.strptime(x[1]["date"], "%d/%m/%Y"))
    
    for name, info in sorted_modules:
        days = get_days_remaining(info["date"])
        print(f"\n{name} (Exam: {info['date']} - {days} days left)")
        print(f"  Chapitre: {draw_progress_bar(info['chapitre_done'], info['chapitre_total'])}")
        print(f"  TD:       {draw_progress_bar(info['td_done'], info['td_total'])}")
    
    input("\nPress Enter to return to menu...")

def update_progress(data):
    clear_screen()
    print_header()
    print("\n--- Update Progress ---")
    
    modules = list(data["modules"].keys())
    for i, module in enumerate(modules):
        print(f"{i+1}. {module}")
    
    try:
        choice_input = input("\nSelect module number (or Enter to cancel): ")
        if not choice_input:
            return

        choice = int(choice_input)
        if 1 <= choice <= len(modules):
            module_name = modules[choice-1]
            module = data["modules"][module_name]
            
            print(f"\nUpdating {module_name}")
            print("1. Chapitre")
            print("2. TD")
            type_choice = input("Select type (1-2): ")
            
            if type_choice == '1':
                print(f"Current Chapitre: {module['chapitre_done']}/{module['chapitre_total']}")
                try:
                    new_val = int(input("Enter new 'Done' count: "))
                    if 0 <= new_val <= module['chapitre_total']:
                        module['chapitre_done'] = new_val
                        save_data(data)
                        print("Progress updated!")
                    else:
                        print(f"Error: Value must be between 0 and {module['chapitre_total']}")
                except ValueError:
                    print("Invalid number.")

            elif type_choice == '2':
                print(f"Current TD: {module['td_done']}/{module['td_total']}")
                try:
                    new_val = int(input("Enter new 'Done' count: "))
                    if 0 <= new_val <= module['td_total']:
                        module['td_done'] = new_val
                        save_data(data)
                        print("Progress updated!")
                    else:
                        print(f"Error: Value must be between 0 and {module['td_total']}")
                except ValueError:
                    print("Invalid number.")
            else:
                print("Invalid choice.")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")
    
    input("\nPress Enter to return to menu...")

def configure_module(data):
    clear_screen()
    print_header()
    print("\n--- Configure Module (Set Totals) ---")
    
    modules = list(data["modules"].keys())
    for i, module in enumerate(modules):
        print(f"{i+1}. {module}")
    
    try:
        choice_input = input("\nSelect module number (or Enter to cancel): ")
        if not choice_input:
            return

        choice = int(choice_input)
        if 1 <= choice <= len(modules):
            module_name = modules[choice-1]
            module = data["modules"][module_name]
            
            print(f"\nConfiguring {module_name}")
            print(f"Current Totals - Chapitre: {module['chapitre_total']}, TD: {module['td_total']}")
            
            try:
                chapitre_input = input(f"Enter new total for Chapitre (current: {module['chapitre_total']}): ")
                if chapitre_input.strip():
                    new_total = int(chapitre_input)
                    if new_total >= 0:
                        module['chapitre_total'] = new_total
                        # Adjust done if it exceeds new total
                        if module['chapitre_done'] > module['chapitre_total']:
                             module['chapitre_done'] = module['chapitre_total']
                    else:
                        print("Total cannot be negative.")

                td_input = input(f"Enter new total for TD (current: {module['td_total']}): ")
                if td_input.strip():
                    new_total = int(td_input)
                    if new_total >= 0:
                        module['td_total'] = new_total
                        # Adjust done if it exceeds new total
                        if module['td_done'] > module['td_total']:
                             module['td_done'] = module['td_total']
                    else:
                        print("Total cannot be negative.")
                
                save_data(data)
                print("Configuration updated!")
            except ValueError:
                print("Invalid input. Please enter numbers.")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")
    
    input("\nPress Enter to return to menu...")

if __name__ == "__main__":
    main()
