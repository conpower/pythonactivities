import random

nicelist=["Mr. Power",]
naughtylist=[""]
nicepresents=["Doll","Batman","Switch OLED"]
naughtypresents=[]

def main():

  choice =''
  while choice !='0':
      print("\n\n*****Santa's Helper V1*****")
      print("1. View Nice list")
      print("2. View Naughty list")
      print("3. Add to nice list")
      print("4. Add to naughty list")
      print("5. Assign a nice present")
      print("6. Assign a naughty present\n")
      choice = input ("Please make a choice: \n\n")
    
      if choice == "6":
          print("code goes here")
      elif choice == "5":
          print(random.choice(nicelist),"will get",random.choice(nicepresents))
      elif choice == "4":
          print("Code goes here")
      elif choice == "3":
        name=input("Who has been nice?")
        nicelist.append(name)
      elif choice == "2":
          print("Code goes here")
      elif choice == "1":
          print(nicelist)
      else:
          print("I don't understand your choice.")
main()
