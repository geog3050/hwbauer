#Problem 1 

mystring = 'hello world'
if 'h' in mystring:
    print('yes')
else:
    print('no')

#Problem 2 --------------------------------------------------------------

mylist = [12409, 120923, 1293, 7357283, 9293]
mylist.sort(reverse=True)
print("Second largest number in the list is:", mylist[1])

#Problem 3 --------------------------------------------------------------

mylist = [12, 2, 3, 7, 16, 12, 14, 2, 3, 7, 16, 12, 14]
duplicates = []
unique_mylist = []

for i in mylist:
    if mylist.count(i) > 1 and i not in duplicates:
        duplicates.append(i)
    else:
        unique_mylist.append(i)

print("Duplicate values in the list are:", duplicates)
print("After removing duplicates:", unique_mylist)

#Problem 4 --------------------------------------------------------------

sitesdepths = {'creek': 1.2, 'river': 3.5, 'pond': 0.8, 'lake': 2.6}
site = input("Enter Name: ")
if site in sitesdepths:
    print("The water depth of", site, "is", sitesdepths[site])
else:
    print("Site not found.")

#Problem 5 --------------------------------------------------------------

import site

sites = [['creek', 1.2], ['river', 3.5], ['pond', 0.8], ['lake', 2.6]]
# print name of each site with a water depth greater than 2 meters
# use a "for" loop to examine each record.
# access the site name using site[0]
# access depth using site[1]
for site in sites:
    if site[1] > 2:
        print(site[0], "has a depth greater than 2 meters")
    elif site[1] <= 2:
        print("No sites have depths greater than 2 meters")
