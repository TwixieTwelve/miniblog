tim = input()
rus = input()

tim_win = False
rus_win = False

if tim == 'ножницы':
    if rus == 'бумага':
        tim_win = True
    elif rus == 'камень':
        rus_win = True

elif tim == 'бумага':
    if rus == 'камень':
        tim_win = True
    elif rus == 'ножницы':
        rus_win = True

elif tim == 'камень':
    if rus == 'ножницы':
        tim_win = True
    elif rus == 'бумага':
        rus_win = True

if tim_win:
    print('Тимур')
if rus_win:
    print('Руслан')