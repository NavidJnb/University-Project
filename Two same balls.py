n = 1
found = False

while n < 1000:

    total = 4 * n

    all_states = total * (total - 1) / 2

    same_color = 4 * n * (n - 1) / 2

    p = same_color / all_states * 100

    if p >= 1 and p <= 2:
        print("تعداد مهره هر رنگ:", n)
        print("احتمال:", p, "%")
        found = True

    n = n + 1

if found == False:
    print("There is no correct number of Balls.")


#چون از نظر ریاضی هیچ عدد صحیحی وجود ندارد که احتمال را بین ۱ تا ۲ درصد قرار دهد؛ به همین دلیل شرط 
# if هیچ‌وقت برقرار نمی‌شود 