#!/usr/bin/env python3
import os, sys
InputLines = []
with open(os.path.join(sys.path[0], "input.txt"), "r") as data:
    for t in data:
        t = t.strip()
        InputLines.append(t)

def MinInstruct(Barcode):
    BarcodeLength = len(Barcode)
    for InstructLength in range(1, BarcodeLength+1):
        ValidInstruct = True
        for y in range(InstructLength):
            CheckSlice = set(Barcode[y::InstructLength])
            if "?" in CheckSlice:
                CheckSlice.remove("?")
            if len(CheckSlice) > 1:
                ValidInstruct = False
                break
        if ValidInstruct:
            return InstructLength

Part1Answer = 0
for i in InputLines:
    Part1Answer += MinInstruct(i)

P2Barcode = "".join(InputLines)
Part2Answer = MinInstruct(P2Barcode)

print(f"{Part1Answer = }")
print(f"{Part2Answer = }")
