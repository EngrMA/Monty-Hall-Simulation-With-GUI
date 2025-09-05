"""
Monty Hall Problem Simulation

This module simulates the Monty Hall problem to demonstrate the probability
advantage of switching doors in the classic game show scenario.
"""


import random


def monty_hall(switch_mode: bool) -> bool:
    """
    Simulate a single round of the Monty Hall problem.
    
    The Monty Hall problem is a probability puzzle based on a game show where
    a contestant chooses one of three doors. Behind one door is a car (prize)
    and behind the other two are goats. After the initial choice, the host
    (who knows what's behind each door) opens one of the remaining doors to
    reveal a goat. The contestant is then given the option to switch their
    choice to the other unopened door or stick with their original choice.
    
    :param switch_mode: If True, the player switches doors after the host reveals a goat.

    If False, the player sticks with their initial choice.
    :return: True if the player wins the car, False otherwise
    """
    doors = ['goat', 'goat', 'car']
    random.shuffle(doors)
    user_choice = random.choice(range(3))
    open_door = random.choice([i for i in range(3) if (doors[i] == 'goat') and (i != user_choice)])

    if switch_mode == True:
        final_choice = [i for i in range(3) if (i != open_door) and (i != user_choice)][0]

    elif switch_mode == False:
        final_choice = user_choice

    return doors[final_choice] == 'car'

def simulation(number_of_simulation: int) -> int:
    """
    Run multiple simulations of the Monty Hall problem.
    
    This function executes the Monty Hall simulation multiple times with both
    switching and not switching strategies to compare their success rates.
    
    :param number_of_simulation: The number of times to run the simulation for each strategy
    
    :return: A tuple containing the number of wins with switching and without switching
    :rtype: tuple(int, int)
    """
    num_wins_with_switching = sum([monty_hall(switch_mode=True) for _ in range(number_of_simulation)])
    num_wins_without_switching =sum([monty_hall(switch_mode=False) for _ in range(number_of_simulation)])
    return num_wins_with_switching, num_wins_without_switching




if __name__ == '__main__':

    number_of_playing = 1000
    num_wins_with_switching, num_wins_without_switching = simulation(number_of_playing)

    print(f"with switching your choice, you have the {(num_wins_with_switching/number_of_playing)*100} % to win")
    print(f"without switching your choice, you have the {(num_wins_without_switching/number_of_playing)*100} % to win")

