print("================================")
print("RURAL ELECTRIFICATION DSS")
print("================================")

village_name = input("Enter village name: ")

households = int(input("Enter number of households: "))

population = int(input("Enter total population: "))

print("\nVILLAGE DETAILS")

print("Village:", village_name)
print("Households:", households)
print("Population:", population)

if households > 0:
    average = population / households
    print("Average family size:", average)

print("\nProject Day 1 completed!")