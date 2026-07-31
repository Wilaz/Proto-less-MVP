import csv

QUANTITY = 2
BARE_PCB_COST = 7 / 5
LOADING_FEE_EA = 1.53
SETUP_FEE = 83.97

with open('PCB.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    pcba = sum(int(row['Qty']) * float(row['Cost (min)']) * QUANTITY + LOADING_FEE_EA for row in reader) + SETUP_FEE
    print(f"${round(pcba / QUANTITY + BARE_PCB_COST, 2)} each, ${round(pcba + BARE_PCB_COST, 2)} total")

        