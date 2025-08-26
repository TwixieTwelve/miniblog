#мастера:

n = int(input())

# переменные для хранения предыдущей фамилии автора и названия книги
previous_book = ''
# переменная флага указывает, сохранен ли порядок сортировки книг:
is_ordered = 'YES'

for i in range(n):
    s = input()
    # извлекаем фамилию автора до первого пробела
    current_surname = s[: s.find(' ')]
    # извлекаем название книги между кавычками «»
    current_title = s[s.find('«') + 1 : s.rfind('»')]
    # склеиваем фамилию автора и название книги
    current_book = current_surname + current_title
    
    # если текущая книга меньше предыдущей
    # то порядок сортировки нарушен
    if current_book < previous_book:
        is_ordered = 'NO'
    
    # обновляем предыдущие значения книги на текущие
    previous_book = current_book

print(is_ordered)





#my:
n = int(input())
mn = ''
mn1 = ''
ctn = 0
surn = ''
name = ''
i = 0
strt = 0

for _ in range(n):
    s = input()
    while s[i] != ' ':
        surn += s[i]
        i += 1
    #print(surn)
    i = 0
    
    for j in range(len(s)):
        if s[j] == '«':
            strt = j + 1
     
    while s[strt] != '»':
        name += s[strt]
        strt += 1
    #print(name)
    strt = 0
    
    
    if mn == '':
        mn = surn
        mn1 = name
    elif surn == mn:
        #print('зашел 1 elif')
        if name > mn1:
            #print('зашел 1 inside')
            mn1 = name
            mn = surn
            ctn += 1
    elif surn > mn:
        #print('зашел 2 elif')
        mn = surn
        mn1 = name
        ctn += 1
    
    
    surn = ''
    name = ''
    
    
#print(ctn)
if ctn == n - 1:
    print("YES")
else:
    print("NO")




#input data:
'''
5
Гоголь Н.В., «Тарас Бульба»
Толстой Л.Н., «Анна Каренина»
Толстой Л.Н., «Детство»
Толстой Л.Н., «Отрочество»
Толстой Л.Н., «Юность»
'''