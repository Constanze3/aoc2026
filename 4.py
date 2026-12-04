
# 1. ?rv

# ?
# r
# v

# ?r
# v_

# ->

# vr
# v_

# 2. o??v???y

# o
# ?
# ?
# v
# ?
# ?
# ?
# y

# o?
# ?v
# ??
# ?y

# o??
# v??
# ?y_

# o??v
# ???y

# o??v?
# ??y__

# ->

# oryvr
# ory__

# oryvrory

def minimum_required_instructions(incomplete_barcode):
    for pattern_length in range(1, len(incomplete_barcode)):
        pattern = incomplete_barcode[:pattern_length]
        if is_valid_pattern(pattern, incomplete_barcode):
            return len(pattern)

    return len(incomplete_barcode)


def is_valid_pattern(pattern, incomplete_barcode):
    cursor = 1

    while True:
        other_start = cursor * len(pattern)
        other_end = other_start + len(pattern)

        if len(incomplete_barcode) <= other_start:
            break

        if len(incomplete_barcode) < other_end:
            other = incomplete_barcode[other_start:] + "_" * (other_end - len(incomplete_barcode))
        else:
            other = incomplete_barcode[other_start:other_end]

        pattern = combine_patterns(pattern, other)
        if pattern is None:
            return False

        cursor += 1

    return True

def combine_patterns(a, b):
    combined = ""
    for i in range(len(a)):
        ai_any = is_any_color(a[i])
        bi_any = is_any_color(b[i])

        if b[i] == a[i]:
            combined += b[i]
        elif bi_any and not ai_any:
            combined += a[i]
        elif ai_any and not bi_any:
            combined += b[i]
        elif ai_any and bi_any:
            combined += "?"
        else:
            return None

    return combined

def is_any_color(c):
    return c == "?" or c == "_"


# print(minimum_required_instructions("rgbrgbrgbr")) # 3
# print(minimum_required_instructions("?rv")) # 2
# print(minimum_required_instructions("o??v???y")) # 5
# print(minimum_required_instructions("??bg?v??")) # 4
# print(minimum_required_instructions("??b?????")) # 1
# print(minimum_required_instructions("???")) # 1

def solve1():
    with open("input4.txt", "r") as f:
        incomplete_barcodes = [x.strip() for x in f.readlines()]

    total_instructions = 0
    for incomplete_barcode in incomplete_barcodes:
        total_instructions += minimum_required_instructions(incomplete_barcode)

    print(total_instructions)

def solve2():
    with open("input4.txt", "r") as f:
        incomplete_barcode = "".join([x.strip() for x in f.readlines()])

    print(minimum_required_instructions(incomplete_barcode))

solve1()
solve2()
