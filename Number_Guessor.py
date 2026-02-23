import streamlit as st
import random

#Title
st.title("Number Guessing Game")
st.write("Guess the secret number between: 1 and 100")
st.write("Hint: The number is divisible by 5")
st.write("You have 7 Attempts")
st.write("Good Luck!")
#Initialize Session State
#Generate Random Number

if 'secret_number' not in st.session_state:
    st.session_state.secret_number=random.choices(range(0,101,5))
    st.session_state.secret_number=st.session_state.secret_number[0]
    st.session_state.attempts_left=7
    st.session_state.game_over=False

#User Input
guess=st.number_input("Enter your guess: ", min_value=1, max_value=100)
#Guess Button
if st.button("Submit Guess") and not st.session_state.game_over:
    if st.session_state.attempts_left>0:
        st.write(f"You entered: {guess}")
        difference=abs(st.session_state.secret_number-guess)
        st.session_state.attempts_left-=1
        if guess==st.session_state.secret_number:
            st.success("Congratulations! You guessed the number")
            st.session_state.game_over=True
        elif difference<=5:
            st.warning("You are Very Close!")
        elif difference<=15:
            st.warning("You are Close!")
        else:
            st.error("You are very Far!")
        st.write(f"Attempts Left: {st.session_state.attempts_left}")
    if st.session_state.attempts_left==0:
        st.error("Game Over! You have no attempts left")
        st.write(f"The secret number was: {st.session_state.secret_number}")
        st.session_state.game_over=True

#Reset Button
if st.button("Reset"):
    st.session_state.secret_number=random.choices(range(0,101,5))
    st.session_state.secret_number=st.session_state.secret_number[0]
    st.session_state.attempts_left=7
    st.session_state.game_over=False
    st.success("Game Reseted!")
