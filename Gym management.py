import os
import time
import string

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class Member:
    def __init__(self, f_name, l_name, m_id, status):
        self.f_name = f_name
        self.l_name = l_name
        self.m_id = m_id
        self.status = status

    def print_card(self):
        print(f"[{self.m_id}] Name: {self.f_name} {self.l_name}")
        print(f"      Status: {self.status}")
        print("-" * 35)

class HussamGym:
    def __init__(self):
        self.members_list = []

    def register_member(self):
        clear_screen()
        print("--- New Membership Form ---")
        f_name = input("Enter first name: ").strip().capitalize()
        l_name = input("Enter last name: ").strip().capitalize()
        
        while True:
            m_id = input("Assign Member ID (numbers): ").strip()
            if m_id.isdigit():
                break
            print("Error: ID must be numeric.")

        print("\nSelect Status:")
        print("1) Active")
        print("2) Inactive")
        stat_choice = input("Choice (default 1): ")
        status = "Active" if stat_choice != '2' else "Inactive"

        new_mem = Member(f_name, l_name, m_id, status)
        self.members_list.append(new_mem)
        
        print(f"\nSuccess! {f_name} is now a member.")
        time.sleep(2)

    def display_directory(self):
        clear_screen()
        if not self.members_list:
            print("The gym roster is currently empty.")
        else:
            print(f"GYM DIRECTORY - {len(self.members_list)} MEMBERS\n" + "="*35)
            for m in self.members_list:
                m.print_card()
        input("\nPress Enter to return...")

    def find_member(self):
        clear_screen()
        if not self.members_list:
            print("No members to search.")
            time.sleep(2)
            return

        query = input("Search by Name, ID, or Status: ").lower()
        results = [m for m in self.members_list if 
                   query in m.f_name.lower() or 
                   query in m.l_name.lower() or 
                   query == m.m_id or 
                   query == m.status.lower()]
        
        print("\n--- Search Results ---")
        if results:
            for m in results:
                m.print_card()
        else:
            print("No matching member found.")
        input("\nPress Enter to continue...")

    def main_menu(self):
        while True:
            clear_screen()
            print("      HUSSAM FITNESS CLUB      ")
            print("===============================")
            print("1) Register New Member")
            print("2) View Member List")
            print("3) Search Database")
            print("4) Exit System")
            print("===============================")
            
            cmd = input("Select Option: ")

            if cmd == '1':
                self.register_member()
            elif cmd == '2':
                self.display_directory()
            elif cmd == '3':
                self.find_member()
            elif cmd == '4':
                print("\nShutting down gym system...")
                break
            else:
                print("\nInvalid selection!")
                time.sleep(1)

if __name__ == "__main__":
    gym = HussamGym()
    gym.main_menu()
