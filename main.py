import numpy as np
import random

Run = True

def predict_outcome(rounds):
    states = ["$10", "$40", "$60", "$0"]
    #Give random values to the matrix B, and normalize each row so that the sum of each row is equal to 1. This ensures that the matrix represents valid transition probabilities for a Markov chain.
    B = np.zeros((4, 4))

    array_0 = np.random.exponential(4, 4)
    array_0 /= np.sum(array_0)
    B[0] = array_0

    array_1 = np.random.exponential(4, 4)
    array_1 /= np.sum(array_1)
    B[1] = array_1  

    array_2 = np.random.exponential(4, 4)
    array_2 /= np.sum(array_2)
    B[2] = array_2  

    array_3 = np.random.exponential(4, 4)
    array_3 /= np.sum(array_3)
    B[3] = array_3


    #This code checks if the sum of each row and column in the matrix A is equal to 1. If any row or column has a sum greater than 1, it prints an error message indicating which row or column has the issue.
    sum_i = 0
    sum_j = 0
    i = 0
    j = 0
    while j < 4:
        sum_i = 0
        i = 0  
        while i < 4:
            sum_i = sum_i + B[j, i]
            i = i + 1
            if sum_i > 1:
                print("ERROR in i\n")
                Run = False

        j = j + 1

    print("\n You have $10 and you random choose how many times to play, winning a certain amount each time but the end round is what you keep.")

    print("\n Current Probability of each state transitioning to each other state:")
    print(B, "\n")

    # We start at "$10", which is index 0
    P_0 = np.array([1, 0, 0, 0])

    # Calculate B^n
    B_n = np.linalg.matrix_power(B, rounds)

    # Calculate exact probabilities (P_0 * B^n)
    P_n = np.dot(P_0, B_n)

    print(f"--- After {rounds} Rounds ---")
    for state, probability in zip(states, P_n):
        print(f"{state}: {probability:.4f}")

    # np.argmax finds the index of the highest probability
    most_likely_index = np.argmax(P_n)
    predicted_state = states[most_likely_index]
    
    print(f"\nMost likely outcome state: {predicted_state}")
    
    # Optional: If you want to simulate one random outcome based on these odds
    simulated_state = np.random.choice(states, p=P_n)
    print(f"Randomly simulated state: {simulated_state}")


if Run == True:
    # Test it for 4 rounds (or any other number!)
    predict_outcome(4)

else: 
    while Run == False:
        predict_outcome(4)


