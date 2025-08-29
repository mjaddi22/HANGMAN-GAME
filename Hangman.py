import random 
def hangman():
 k=0
 rt=""
 dead=[""" +---+
  |   |
      |
      |
      |
      |
=========""","""+---+
  |   |
  O   |
      |
      |
      |""","""+---+
  |   |
  O   |
 /|   |
      |
      |
=========""",""" +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""","""+---+
  |   |
  O   |
 /|\  |
 /    |
      |
========="""]
 words=[ "canada","maroc","eygpt","dzair","tunisia","saudi"]
 random_word=random.choice(words)

 d=["_"]*len(random_word)
 print(d) 
     
 i=6
 lm=0
 r=0
 while "_" in d and i>0 :
   lo=input("guess the lettre ")
   if lo not in random_word:
     i-=1
     
     r+=1
     print(f"chances {i}")
     for o in range(r):
      if o==5:
       break
      
     
      else:
       print(dead[o])
     print(f"chances {i}")
       
   
   for e in range(len(random_word)): 
     
     if random_word[e]==lo:
       d[e]=lo   
       s=" ".join(d)
       print(s)
       print(f"chances {i}")
       if rt == lo :
        print("try again!")
   rt=lo
   
 if i==0:
   print("loser")
   print("""+---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""")
   ag=input("you wanna play again?? if yeah write yes : ")
   if ag=="yes":
    hangman()
   else :
    print("oky!!")
 else:
  print("you won!!")
  ag=input("you wanna play again?? if yeah write yes : ")
  if ag=="yes":
   hangman()
  else :
   print("oky!!")
hangman()


