tim = input()
rus = input()

tim_win = False
rus_win = False

#ножницы!
if tim == 'ножницы':
    if rus == 'бумага':
        tim_win = True
    elif rus == 'ящерица':
        tim_win = True
    elif rus == 'камень':
        rus_win = True
    elif rus == 'Спок':
        rus_win = True

#бумага!
elif tim == 'бумага':
    if rus == 'камень':
        tim_win = True
    elif rus == 'Спок':
        tim_win = True
    elif rus == 'ножницы':
        rus_win = True
    elif rus == 'ящерица':
        rus_win = True


#камень!
elif tim == 'камень':
    if rus == 'ножницы':
        tim_win = True
    elif rus == 'ящерица':
        tim_win = True
    elif rus == 'бумага':
        rus_win = True
    elif rus == 'Спок':
        rus_win = True


#ящерица
elif tim == 'ящерица':
    if rus == 'Спок':
        tim_win = True
    if rus == 'бумага':
        tim_win = True
    elif rus == 'ножницы':
        rus_win = True
    elif rus == 'камень':
        rus_win = True


#Спок
elif tim == 'Спок':
    if rus == 'ножницы':
        tim_win = True
    if rus == 'камень':
        tim_win = True
    elif rus == 'бумага':
        rus_win = True
    elif rus == 'ящерица':
        rus_win = True


if tim_win:
    print('Тимур')
if rus_win:
    print('Руслан')