from shared.process_input import process_input

data = process_input(2).strip()


pattern = "roygbv"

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
