def reverse_bit(num):
    result = 0
    bits = num.bit_length()
    for i in range(bits):
        bit = num & 1
        result = (result<< 1)| bit
        num >>= 1
    return result

number = int(input("Enter a number:"))
reversed_num=(reverse_bit(number))
print(f"Original Number:{number}")
print(f"Reversed Bit Number: {reversed_num}")