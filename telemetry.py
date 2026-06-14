import math 
import os

#function: read file + convert to bytes
def read_signal_file(filename):
    with open(filename, "r") as f:
        hex_data = f.read().strip() #reading string
    data = bytes.fromhex(hex_data) #convert hex string → raw bytes
    return data


#function: parse telemetry
def parse_telemetry(data):
    print (data.hex()) #debug

    #telemetry chunks as bytes 
    name = data[0:4]
    type_val = data[4]
    sequence_count = data[5]
    battery_volt = data[6:8]

    #check as hex
    print(f"name = {name.hex()}")
    print(f"type_val = {type_val:02x}")
    print(f"sequence_count = {sequence_count:02x}")
    print(f"battery_volt = {battery_volt.hex()}")

    #results
    name = name.decode("ascii")
    type_val = type_val
    sequence_count = sequence_count
    battery_volt =  int.from_bytes(battery_volt, byteorder="big") * 0.1


    print(f"name is {name}")
    print(f"type is {type_val}")
    print(f"sequence_count is {sequence_count}")
    print(f"battery_volt is {battery_volt}")


#main
data = read_signal_file("signal.txt")
parse_telemetry(data)