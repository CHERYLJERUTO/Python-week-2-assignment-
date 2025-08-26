Admins = {"Dedan", "Chakin"}
Editors = {"Chakin", "Horse"}

#Combine both groups
All_users = Admins.union(Editors) 
Admins_Editors = Admins.intersection(Editors)
Admins = Admins.difference(Editors)
Editors = Editors.difference(Admins)
 
print ("All users:", All_users)
print ("Admins and Editors:", Admins_Editors)
print ("Admins:", Admins)
print ("Editors:", Editors)
