from shared.process_input import process_input

barcodes = process_input(4).splitlines()

colours = "roybgv"


def calculate_length(barcode: str):
    for length in range(1, len(barcode) + 1):
        slots = ["?" for _ in range(length)]
        is_match = True

        for i, char in enumerate(barcode):
            if char == "?":
                continue

            if slots[i % length] == "?":
                slots[i % length] = char
            elif slots[i % length] != char:
                is_match = False
                break

        if is_match:
            return length


min_sum = sum(calculate_length(barcode) for barcode in barcodes)
print(min_sum)
