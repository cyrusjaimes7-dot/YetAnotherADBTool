from Back_End.ADBCR import RunCommand
from rich import print as rprint
import asyncio

# finished
def GetConnectedDevices():
    raw_output = RunCommand("devices")

    devices: list[str] = []
    for line in raw_output.splitlines()[1:]:
        parts = line.split()
        if parts and parts[-1] == "device":
            devices.append(parts[0])
    return devices

# finished
def ConnectViaTCP():
    RunCommand("connect", input("TCP and IP in wireless debugging(123.456.1.2:1234): "))
    GetConnectedDevices()

# unfinished
async def ConnectViaUSB():
    # in front end, add ui to make this usable
    print("Connect USB Device, in developer options change the USB mode to File Transfer(MTP)\n")
    while True:
        await asyncio.sleep(10)

