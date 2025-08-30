from decimal import ROUND_UP
import img


scores = []
sum = 0
Ax = 0
while True:
    score = input("score: ")
    if score == 'q':
        break
    elif score == 'A':
        Ax+=1
        score = 0
    else:
        scores.append(int(score))

x = len(scores)
if (Ax > round(int(x*0.25))):
    print(round(int(x*0.25)))
    print("DROP")
    img.play()
else:
    for score in scores:
        sum += score
    avg = sum/x
    print(avg)
    if avg >= 60:
        print("PASS")
        img.play()
    else:
        print("FAIL")
        img.play()


