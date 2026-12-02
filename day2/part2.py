from shared.process_input import process_input

data = process_input(2).strip()
pattern = "roygbv"

custom_alf = pattern[0] + pattern[:0:-1]
data = sorted(data, key=lambda word: [custom_alf.index(i) for i in word])


current_i = 0
total_steps = 0
for instr in data:
    print(instr)
    instr_i = pattern.index(instr)

    if instr_i <= current_i:
        total_steps += len(pattern)

    total_steps += instr_i - current_i
    current_i = instr_i

print(total_steps)
