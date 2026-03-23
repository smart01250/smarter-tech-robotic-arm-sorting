# Package Sorting Exercise

## Overview
This function classifies packages into:
- STANDARD
- SPECIAL
- REJECTED

Based on volume and mass.

## Rules
- Bulky: volume >= 1,000,000 OR any dimension >= 150
- Heavy: mass >= 20

## Logic
- Both bulky and heavy -> REJECTED
- Either bulky or heavy -> SPECIAL
- Otherwise -> STANDARD

## Run
python main.py

## Test
python test_main.py
