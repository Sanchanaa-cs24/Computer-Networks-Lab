
def xor(a, b):
    result = ''
    for i in range(1, len(b)):
        result += '0' if a[i] == b[i] else '1'
    return result


def divide(data, poly):
    n = len(poly)
    temp = data[:n]

    for i in range(n, len(data) + 1):
        if temp[0] == '1':
            temp = xor(temp, poly)
        else:
            temp = xor(temp, '0' * n)

        if i < len(data):
            temp += data[i]

    return temp


data = input("Enter data to be transmitted: ")
poly = input("Enter the generating polynomial: ")

padded = data + '0' * (len(poly) - 1)

print("\nData padded with N-1 zeros:", padded)

crc = divide(padded, poly)

print("CRC or check value is:", crc)

final_data = data + crc

print("Final data to be sent:", final_data)

received = input("Enter the data received: ")

remainder = divide(received, poly)

if '1' in remainder:
    print("Error detected!")
else:
    print("No error detected. Data received correctly.")
