import numpy as np
import sys
from PIL import Image

def rule_step(arr, rule, wraparound=True):
    next_arr = np.zeros(arr.shape, dtype=bool)
    for i in range(1,len(arr)-1):
        next_arr[i] = rule[int(np.packbits(arr[i-1:i+2],bitorder='little'))]
    if wraparound:
        next_arr[0] = rule[int(np.packbits([arr[-1], arr[0], arr[1]],bitorder='little'))]
        next_arr[-1] = rule[int(np.packbits([arr[-2], arr[-1], arr[0]],bitorder='little'))]
    else:
        next_arr[0] = rule[int(np.packbits([True, arr[0], arr[1]],bitorder='little'))]
        next_arr[-1] = rule[int(np.packbits([arr[-2], arr[-1], True],bitorder='little'))]

    return next_arr

def int_to_bits_pack(n, length):
    # build enough bytes to hold the bits
    num_bytes = (length + 7) // 8
    data = n.to_bytes(num_bytes, byteorder='big')
    bits = np.unpackbits(np.frombuffer(data, dtype=np.uint8))
    return bits[-length:].astype(bool)[::-1]
    
def main(rule_number=198, first_row=None, rows=50,wraparound=True):
    if rule_number < 0 or rule_number > 255:
        raise ValueError("Rule number must be between 0 and 255")
    rule = int_to_bits_pack(rule_number, 8)
    print(rule)
    arr = np.array(list(map(lambda x: x == '#', first_row)), dtype=bool) if first_row is not None else np.zeros(50, dtype=bool)
    if first_row is None:
        arr[len(arr) // 2] = True

    img_arr = np.zeros((rows, len(arr)), dtype=np.uint8)
    for y in range(rows):
        img_arr[y] = 255*arr.astype(np.uint8)
        arr = rule_step(arr, rule, wraparound)
    img = Image.fromarray(img_arr, mode='L')
    img.save(f"wolfram_rule_{rule_number}_first_row_{first_row}_rows_{rows}_{'wrap' if wraparound else 'no_wrap'}.png")
    img.show()
    
if __name__ == "__main__":
    first_row = sys.argv[2] if len(sys.argv) > 2 else None
    rows = int(sys.argv[3]) if len(sys.argv) > 3 else 50
    wraparound  = int(sys.argv[4]) if len(sys.argv) > 4 else True
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 198, first_row, rows, wraparound)