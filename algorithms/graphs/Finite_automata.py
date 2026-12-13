def dfa(word, transitions, start, final_states):
    state = start

    for symbol in word:
        if (state, symbol) not in transitions:
            return False

        state = transitions[(state, symbol)]

    return state in final_states


transitions = {
    (0, 'a'): 1,
    (1, 'a'): 1,
    (1, 'b'): 2,
    (2, 'b'): 2
}

word = "aab"

print(dfa(word, transitions, 0, {2}))