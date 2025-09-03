import random

def games():
  print("Lets start the game ")
  score_number=random.randint(1,100)
  with open("highscore.txt") as f:
    highscore=f.read()
    if highscore!="":
      highscore=int(highscore)
    else:
      highscore=0

  print(f"Your score is {score_number} ")
  if score_number>highscore:
    with open("highscore.txt","w") as f:
      f.write(str(score_number))

  return score_number

games()
    