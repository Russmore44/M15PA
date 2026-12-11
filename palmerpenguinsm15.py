#PalmerPenguinsM15
#Russell Thompson
#12/11/2026
#Module 15 Lab and Programming Assignment

#Palmer Penguins species data
species = ["Adelie", "Chinstrap", "Gentoo"]
counts = [151, 68, 123]

print("Palmer Penguins Analysis")
print()

#Calculate the total number of penguins
#Corrected statement by adding all three counts
total = counts[0] + counts[1] + counts[2]

#Find the species with the largest count
#Change (min) to (max) from smallest to largest
largest_index = counts.index(max(counts))
largest_species = species[largest_index]
largest_count = counts[largest_index]

#Calculate the percentage of the largest species
percentage = largest_count / total * 100

#Display the results
print("Total penguins:", total)
print("Largest species:", largest_species)
print("Largest count:", largest_count)
print(f"Percentage of total: {percentage:.2f}%")



