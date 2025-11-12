import turtle
import pandas
from text_displayer import TextDisplayer

screen = turtle.Screen()
screen.title("U.S States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

text_displayer = TextDisplayer()
states_data = pandas.read_csv("50_states.csv")
all_states = states_data.state.to_list()
correct_guesses = []

while len(correct_guesses) < 50:

    answer_state = screen.textinput(title=f"{len(correct_guesses)}/50 States Correct", prompt="What's another state's name? ").title()
    guessed_state = states_data[states_data.state == answer_state]

    if answer_state == "Exit":
        missed_states = []
        for state in all_states:
            if state not in correct_guesses:
                missed_states.append(state)
        missed_states_data = pandas.DataFrame(missed_states)
        missed_states_data.to_csv("states_to_learn.csv")
        break
    if answer_state in all_states:
        correct_guesses.append(answer_state)
        state_name = guessed_state.state.item()
        state_x = int(guessed_state.x.item())
        state_y = int(guessed_state.y.item())
        text_displayer.write_state_name(name=state_name, x=state_x, y=state_y)
    else:
        # Refocus the screen if guess is wrong
        screen.update()


