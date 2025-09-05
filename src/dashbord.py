"""
Monty Hall Problem Streamlit GUI

This module creates a Streamlit web application to visualize the Monty Hall problem
simulation in real-time, showing the win percentages for both switching and not switching strategies.

Author:Mohammad Amin Amrovani
"""

import streamlit as st
import time

from monty_hall import simulation

# Display an image illustrating the Monty Hall problem
st.image("https://dylannalex.github.io/assets/img/posts/2023-08-22-monty_hall/problem.png", width=700)

# Set the title of the web application
st.title(" Monty Hall Simulation 🐐 ")

# Create a number input widget for users to specify the number of games to simulate
number_of_games = st.number_input("Enter numbers of game to simulate", max_value=100000, min_value=1, value=100)

# Create two columns for displaying the results side by side
col1, col2 = st.columns(2)

# Set subheaders for each column
col1.subheader("Win Percentage With Switching")
col2.subheader("Win Percentage Without Switching")

# Create line charts in each column to visualize the win percentages over time
chart1 = col1.line_chart(x=None, y=None, height=500)
chart2 = col2.line_chart(x=None, y=None, height=500)

# Initialize charts with a starting value to ensure proper y-axis scaling
chart1.add_rows([1.0])  # Add a row to ensure the chart y-axis starts at 1
chart2.add_rows([1.0])  # Add a row to ensure the chart y-axis starts at 1

# Initialize counters for tracking wins
wins_switching = 0
wins_no_switching = 0

# Run the simulation for the specified number of games
for i in range(number_of_games):
    # Run a single simulation for both strategies
    num_wins_with_switching, num_wins_without_switching = simulation(number_of_simulation=1)

    # Update win counters
    wins_switching += num_wins_with_switching
    wins_no_switching += num_wins_without_switching

    # Calculate and update the current win percentages
    chart1.add_rows([wins_switching/(i + 1)])
    chart2.add_rows([wins_no_switching/(i + 1)])

    # Add a small delay to visualize the simulation progress
    time.sleep(0.01)
