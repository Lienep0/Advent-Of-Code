with open("input.txt", "r") as f:
    barcodes = list(map(str.strip, f.readlines()))

def is_length_correct(barcode, length):
    barcode_index = 0
    instructions = ["?" for _ in range(length)]
    while True:
        segment_end = barcode_index + length if barcode_index + length < len(barcode) else len(barcode)
        current_segment = barcode[barcode_index:segment_end]
        for i, c in enumerate(current_segment):
            if c != "?":
                if instructions[i] == "?":
                    instructions[i] = c
                elif instructions[i] != c:
                    return False
        if segment_end == len(barcode):
            return True
        barcode_index = segment_end

total = 0
colors = "roygbv"
for barcode in barcodes:
    i_length = 1
    while True:
        if is_length_correct(barcode, i_length):
            total += i_length
            break
        i_length += 1
print(total)