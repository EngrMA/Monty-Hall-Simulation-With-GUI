# Monty Hall Problem with GUI

A Python implementation and interactive visualization of the famous Monty Hall probability problem, demonstrating the counterintuitive advantage of switching doors.

## Overview

The Monty Hall problem is a probability puzzle based on the American television game show "Let's Make a Deal." This project provides:
- A Python simulation of the Monty Hall problem
- An interactive Streamlit web application to visualize the results in real-time
- Statistical evidence showing the advantage of switching doors

## Problem Description

In the Monty Hall problem:
1. A contestant is presented with three doors
2. Behind one door is a car (the prize), behind the other two are goats
3. The contestant selects a door
4. The host (who knows what's behind each door) opens one of the remaining doors to reveal a goat
5. The contestant is given the choice to stick with their original selection or switch to the other unopened door

Counterintuitively, switching doors gives the contestant a 2/3 chance of winning, while sticking with the original choice gives only a 1/3 chance.

# Project Structure

```
.
├─ README.md
├─ requirements.txt
└─ src
   ├─ monty_hall.py
   └─ app.py
```
- `README.md`: This descriptive file
- `requirements.txt`: Contains all the required modules and libraries needed to run the project
- `src/monty_hall.py`: Contains the Python program to simulate the Monty Hall game
- `src/app.py`: The Streamlit application file to display an interactive dashboard

## Requirements

- Python 3.10 or higher
- Streamlit

To install necessary packages, run 
```bash
pip install -r requirements.txt
```


## Usage

You can play the Monty Hall game simulation by adding the `src` directory to the PYTHONPATH and running:

`python src/monty_hall.py`

To start the Streamlit dashboard, run: 

`streamlit run src/dashbord.py`

## Results

On running the Streamlit application, you will see an input field where you can specify the number of games to simulate. The app will then perform a simulation for each game, both where the contestant switches doors and where they don't. Lastly, the dashboard will display the win percentages dynamically as two separate line charts - showing how the likelihood of winning changes based on your decision to switch or not to switch doors.
