import random
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-t', '--trials', help='Number of trials, default is 100,00', type=int, default=10000)
parser.add_argument('-d', '--doors', help='Number of doors, default is 3', type=int, default=3)

args = parser.parse_args()
NUM_TRIALS = args.trials
NUM_DOORS = args.doors

def monty_hall_simulation(num_trials):
    switch_wins = 0
    stay_wins = 0

    for _ in range(num_trials):
        # Randomly place the car behind one of NUM_DOORS doors
        car = random.randint(0, NUM_DOORS - 1)

        # Player picks a random door
        player_choice = random.randint(0, NUM_DOORS - 1)

        # Host opens a door that:
        # - is not the player's choice
        # - does not have the car
        remaining_doors = [door for door in range(NUM_DOORS)
                        if door != player_choice and door != car]
        
        host_opens = random.choice(remaining_doors)

        # If player switches, they take the only unopened door left
        switch_choice = next(door for door in range(NUM_DOORS)
                            if door != player_choice and door != host_opens)

        # Check results
        if switch_choice == car:
            switch_wins += 1
        if player_choice == car:
            stay_wins += 1

    return switch_wins, stay_wins

switch_wins, stay_wins = monty_hall_simulation(NUM_TRIALS)

# Calculate win percentages
switch_rate = switch_wins / NUM_TRIALS
stay_rate = stay_wins / NUM_TRIALS

print(f"Total trials: {NUM_TRIALS}, Doors: {NUM_DOORS}, host opens 1 door")
print(f"Switching wins: {switch_wins} ({switch_rate:.2%})")
print(f"Staying wins: {stay_wins} ({stay_rate:.2%})")