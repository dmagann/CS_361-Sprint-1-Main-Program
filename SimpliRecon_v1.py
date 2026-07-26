# SimpliRecon.py
# Main Program Implementation
# CS 361 - Software Engineering I
# Daniel Magann
# Sources: https://www.fortinet.com/resources/cyberglossary/wardriving
# geeksforgeeks.org/computer-networks/wardriving-introduction/
# https://github.com/10xJSChad/climenu
# https://github.com/topics/wardriving
# 7/26/2026
# Description: This is the first implementation of the SimpiRecon main program.
# It uses a simple, text-based menu to allow the user to select from a few options. In its
# current state, it does not perform actual wireless reconiassance. It simultates the process
# with samlple print statements and input.
#!/usr/bin/env python3
"""
SimpliRecon - Milestone #1 Main Program Implementation
"""

import sys
import os

# System state tracking
state = {
    "interface": "wlan0",
    "mode": "Client"
}

# Clear terminal screen
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title, description):
    """
    Prints banner, title, and description
    """
    clear_screen()
    print("================================================================================")
    print(f"                                  SimpliRecon                                  ")
    print("================================================================================")
    print(f"=== {title} ===")
    print(f"*{description}\n")

def print_status():
    """
    Shows system status
    """
    print(f"[!] Status: [Current Interface: {state['interface']}] | Mode: [{state['mode']}]")
    print("================================================================================")

def get_choice(prompt_text, valid_options):
    """
    Handler to prevent crashes from unexpected input.
    """
    while True:
        try:
            choice = input(prompt_text).strip()
            if choice in valid_options:
                return choice
            print("[!] Invalid selection. Please enter a valid option from the menu.")
        except (KeyboardInterrupt, EOFError):
            print("\n[!] Operation cancelled by user.")
            return None

def toggle_monitor_mode():
    """
    Sub-menu for switching NIC mode
    """
    while True:
        print_header(
            "Toggle Monitor Mode", 
            "Changes the status of the Network Interface Card (NIC)"
        )
        print("[1] Enable Monitor Mode")
        print("[2] Disable Monitor Mode (Enable Client Mode)")
        print("[3] Return to Main Menu")
        print()
        print_status()
        
        choice = get_choice("[#] Please Enter a selection (1-3): ", ["1", "2", "3"])
        
        if choice == "1":
            print(f"\n[+] Executing airmon-ng to switch {state['interface']} into Monitor Mode...")
            state["interface"] = "wlan0mon"
            state["mode"] = "Monitor"
            print(f"[+] Execution successful! Interface is now {state['interface']}.")
            input("\n[Press Enter to continue...]")
        elif choice == "2":
            print(f"\n[+] Disabling Monitor Mode on {state['interface']}...")
            state["interface"] = "wlan0"
            state["mode"] = "Client"
            print(f"[+] Interface restored to Client mode ({state['interface']}).")
            input("\n[Press Enter to continue...]")
        elif choice == "3" or choice is None:
            break

def wireless_recon():
    """
    Sub-menu for passive wireless reconnaissance
    """
    while True:
        print_header(
            "Wireless Recon", 
            "Launches the wireless recon tool that observes the Wi-Fi spectrum"
        )
        print("[1] Begin Passive Wireless Scan")
        print("[2] Begin Passive Scan With GPS Enabled (Requires external GPS hardware)")
        print("[3] Return to Main Menu")
        print()
        print_status()
        
        choice = get_choice("[#] Please Enter a selection (1-3): ", ["1", "2", "3"])
        
        if choice == "1":
            print(f"\n[+] Beginning Passive Wireless Scan on {state['interface']}...")
            print("[+] Observing spectrum... (Press Ctrl+C to return)")
            input("\n[Simulated Scan Running - Press Enter to stop scan...]")
        elif choice == "2":
            print(f"\n[+] Initializing external GPS module...")
            print(f"[+] Beginning GPS-tagged Passive Scan on {state['interface']}...")
            input("\n[Simulated Scan Running - Press Enter to stop scan...]")
        elif choice == "3" or choice is None:
            break

def exit_program():
    """
    Confirmation of exit
    """
    print_header("Exit", "Exit the SimpliRecon Application")
    print("[?] Are you sure you want to exit the program?")
    print("[Y] Exit Program")
    print("[N] Return to Main Menu")
    print("================================================================================")
    
    choice = get_choice("[#] Please Enter a selection (Y/N): ", ["y", "Y", "n", "N"])
    
    if choice in ["y", "Y"]:
        print("\n[+] Exiting SimpliRecon. Safe travels!")
        sys.exit(0)
    return False

def main_menu():
    """
    Main menu 
    """
    while True:
        print_header(
            "Main Menu", 
            "A simple wireless reconnaissance program that passively monitors 2.4/5GHz"
        )
        print("[1] Toggle Monitor Mode")
        print("[2] Begin Passive Wireless Recon")
        print("[3] Exit")
        print()
        print_status()
        
        choice = get_choice("[#] Please Enter a selection (1-3): ", ["1", "2", "3"])
        
        if choice == "1":
            toggle_monitor_mode()
        elif choice == "2":
            wireless_recon()
        elif choice == "3":
            exit_program()

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n[!] Program terminated safely.")
        sys.exit(0)