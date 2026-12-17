"""
Sample input:
meatball_weights = [8, 9, 3, 5]
num_participants = 4
daily_quantity = 2

Sample output:
Index of the Last Served Person: 3
"""

def find_last_served_person(meatball_weights, num_participants, daily_quantity):
    current_person = 1

    while meatball_weights:
        current_meatball = meatball_weights[0]  # Serve the meatball from the front of the list
        meatball_weights = meatball_weights[1:]  # Remove the served meatball from the list
        current_meatball -= daily_quantity
        
        if current_meatball > 0:
            meatball_weights.append(current_meatball)  # If meatball remains, add it back to the list
        
        print(f"Remaining Meatballs for Person {current_person + 1}: {meatball_weights if meatball_weights != [] else [0]}")
        current_person = (current_person + 1) % num_participants  # Move to the next person's index

    return current_person

def main():
    meatball_weights = [8, 9, 3, 5]
    print("Initial Meatballs for Person 1:", meatball_weights)
    
    num_participants = len(meatball_weights)
    daily_quantity = 2
    print(f"Quantity reduced on each step: {daily_quantity} kgs")
    last_served_person = find_last_served_person(meatball_weights, num_participants, daily_quantity)
    print("\nIndex of the Last Served Person:", last_served_person)

if __name__ == "__main__":
    main()
