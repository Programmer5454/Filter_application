import string

# Welcome letter for user
print("           *** Welcome to « Names Filter Application » ***")

# Ask from user enter names
name=input("-Please, Enter names :").split()

while name:
  filter=input("\n-What is the letter do you want to filter it :")

  # Loop Work
  for y in filter:
  
    for x in name:
      # Condition Work
      if x and x[0].lower() == y.lower() :
        print(x)