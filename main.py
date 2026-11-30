student = input("Unesi ime studenta:")
ocjena1 = float(input("Prva ocjena:"))
ocjena2 = float (input("Druga ocjena:"))
prosjek = (ocjena1 + ocjena2) / 2

if average >= 6:
    print ("STudent passed!")
else:
    print("Student failed!")

print("Student:", student)
print ("Prosjek:", prosjek)
