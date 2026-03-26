'''
На вход программе подаётся строка текста, в которой буква «h» встречается 
как минимум два раза. Напишите программу, которая возвращает исходную строку 
и переворачивает последовательность символов, заключённую между первым и 
последним вхождением буквы «h».
'''
'''
Sample Input 1:
abch12345h

Sample Output 1:
abch54321h
'''

s = input()

current = s[s.find("h") + 1 : s.rfind("h")]
upheaval = ''
res = ''

for i in range(len(current) - 1, -1, -1):
    upheaval += current[i]

res = s.replace(current, upheaval)

print(res)