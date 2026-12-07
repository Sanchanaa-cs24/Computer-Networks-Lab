
bucket_size = int(input("Enter bucket capacity: "))
output_rate = int(input("Enter output rate: "))
n = int(input("Enter number of packets: "))
bucket = 0

for i in range(n):
    packet = int(input("Enter packet size: "))

    if bucket + packet > bucket_size:
        print("Packet dropped")
    else:
        bucket += packet
        print("Packet added:", packet)

    sent = min(bucket, output_rate)
    bucket -= sent

    print("Packets sent:", sent)
    print("Packets remaining:", bucket)
