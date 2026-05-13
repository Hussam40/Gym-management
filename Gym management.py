import os
import time
import string
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class Gym:
    def __init__ (self, first_name, last_name, id, membership):
        self.first_name = first_name
        self.last_name = last_name
        self.id = id
        self.membership = membership
    
    def print_info(self):
        print(f'Member first name: {self.first_name}')
        print(f'Member last name: {self.last_name}')
        print(f'Member ID: {self.id}')
        print(f'Member membership: {self.membership}')
        print('_' * 20)

def new_member():
    first_name = input('Enter your first name: ')
    last_name = input('Enter your last name: ')
    
    while True:
        id = input('Enter your ID: ')
        if id not in string.digits:
            print('Please enter a number')
            continue
        else:
            break
    
    while True:
        membership = input('Is your membership vaild(Yes, No)? ').lower()
        if membership not in ['yes', 'no']:
            print('Please enter Yes or No')
            continue
        
        if membership == 'yes':
            membership = 'Membership is vaild'
        
        else:
            membership = 'Mmebership has expired'
        break
    return Gym(first_name, last_name, id, membership)

def search_for_member(members):
    time.sleep(1)
    clear_screen()
    print('''
Search by:\n
1. Mmeber first name
2. Member ID
3. Member membership\n''' )
    choice = input('Enter your choice: ')

    found_members = []

    if choice == '1':
        first_name = input('Enter the member name: ')
        for x in members:
            if x.first_name == first_name:
                found_members.append(x)
    
    elif choice == '2':
        id = input('Enter the ID: ')
        for x in members:
            if x.id == id:
                found_members.append(x)
            
    elif choice == '3':
        membership = input('Enter the membership(Active , Expired): ').lower()
        for x in members:
            if membership == 'active':
                 if x.membership == 'Membership is vaild':
                   found_members.append(x)

            elif membership == 'expired':
                if x.membership == 'Mmebership has expired':
                 found_members.append(x)
    
    else:
        print('\nError, please choose from the options!')
        time.sleep(2)
   
    if found_members:
        clear_screen()
        print('Found member...\n')
        for x in found_members:
            time.sleep(3)
            x.print_info()
        print('Searching finished.')
        time.sleep(8)
        
    else:
        print('\nMember did not found!')
        time.sleep(2)


members = []

while True:
    clear_screen()
    print('''
| Welcome to members management |
          
choose an action:
          
1. Add a member
2. Display all members
3. Search for member
4. Exit''')
    
    choice = input('\nEnter your choice: ')

    if choice == '1':
        time.sleep(1)
        clear_screen()
        members.append(new_member())
        print('\nMember added successfully!')
        time.sleep(2)
    
    elif choice == '2':
        if members:
            time.sleep(1)
            clear_screen()
            print('Displaying all members...\n')
            for member in members:
                time.sleep(3)
                member.print_info()
                exit = input('Press enter to continue')

        else:
            print('Sorry, There is no member to display')
            time.sleep(2)
    
    elif choice == '3':
        if members:
            search_for_member(members)
        else:
            print('\nSorry, There is no members to search!')
            time.sleep(2)

    elif choice == '4':
        print('\nExiting...')
        break

    else:
        print('\nError, Please choose from the options!')
        time.sleep(3)
