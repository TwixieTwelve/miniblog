import heapq
from collections import Counter, defaultdict
import math
import os

class Node:
    """Класс узла дерева Хаффмана"""
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
        self.code = ''
    
    def __lt__(self, other):
        return self.freq < other.freq

class HuffmanCoding:
    """Класс для кодирования методом Хаффмана"""
    
    def __init__(self):
        self.codes = {}
        self.reverse_codes = {}
        self.tree_root = None
    
    def build_tree(self, text):
        """Построение дерева Хаффмана"""
        if not text:
            return None
        
        # Подсчет частот символов
        frequency = Counter(text)
        
        # Создание узлов для каждого символа
        heap = [Node(char, freq) for char, freq in frequency.items()]
        heapq.heapify(heap)
        
        # Построение дерева
        while len(heap) > 1:
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            
            # Создание родительского узла
            parent = Node(None, left.freq + right.freq)
            parent.left = left
            parent.right = right
            
            heapq.heappush(heap, parent)
        
        self.tree_root = heap[0] if heap else None
        return self.tree_root
    
    def generate_codes(self, node=None, code=""):
        """Генерация кодов для символов"""
        if node is None:
            node = self.tree_root
        
        if node.char is not None:
            self.codes[node.char] = code or "0"
            self.reverse_codes[code or "0"] = node.char
            return
        
        if node.left:
            self.generate_codes(node.left, code + "0")
        if node.right:
            self.generate_codes(node.right, code + "1")
    
    def encode(self, text):
        """Кодирование текста"""
        if not text:
            return ""
        
        encoded = "".join(self.codes[char] for char in text)
        return encoded
    
    def decode(self, encoded_text):
        """Декодирование текста"""
        if not encoded_text:
            return ""
        
        decoded = ""
        current_code = ""
        
        for bit in encoded_text:
            current_code += bit
            if current_code in self.reverse_codes:
                decoded += self.reverse_codes[current_code]
                current_code = ""
        
        return decoded
    
    def print_tree(self, node=None, prefix="", is_left=True):
        """Вывод дерева в консоль"""
        if node is None:
            node = self.tree_root
            print("Дерево Хаффмана:")
            if node is None:
                print("Пустое дерево")
                return
        
        if node.char is not None:
            print(f"{prefix}{'└── ' if not is_left else '├── '}Символ: '{node.char if node.char != ' ' else 'пробел'}', Частота: {node.freq}")
        else:
            print(f"{prefix}{'└── ' if not is_left else '├── '}Внутренний узел, Частота: {node.freq}")
            prefix += "    " if not is_left else "│   "
            if node.left:
                self.print_tree(node.left, prefix, True)
            if node.right:
                self.print_tree(node.right, prefix, False)
    
    def print_code_table(self):
        """Вывод таблицы кодов"""
        print("\n" + "="*60)
        print("ТАБЛИЦА КОДОВЫХ ПОСЛЕДОВАТЕЛЬНОСТЕЙ (Хаффман)")
        print("="*60)
        print(f"{'Символ':<15} {'Код':<20} {'Длина кода':<15}")
        print("-"*60)
        
        for char, code in sorted(self.codes.items(), key=lambda x: x[1]):
            display_char = char if char != ' ' else 'пробел'
            if char == '\n':
                display_char = '\\n'
            print(f"{display_char:<15} {code:<20} {len(code):<15}")
        
        print("="*60)

class ShannonFanoCoding:
    """Класс для кодирования методом Шеннона-Фано"""
    
    def __init__(self):
        self.codes = {}
        self.tree_root = None
    
    def build_tree(self, text):
        """Построение дерева Шеннона-Фано"""
        if not text:
            return None
        
        # Подсчет частот символов
        frequency = Counter(text)
        # Сортировка по убыванию частоты
        sorted_items = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
        
        self._shannon_fano(sorted_items, "")
        return self.tree_root
    
    def _shannon_fano(self, items, prefix):
        """Рекурсивное построение кодов Шеннона-Фано"""
        if len(items) == 1:
            self.codes[items[0][0]] = prefix or "0"
            return
        
        # Разделение на две группы с примерно равной суммой частот
        total_freq = sum(freq for _, freq in items)
        sum_freq = 0
        split_index = 0
        
        for i, (_, freq) in enumerate(items):
            if sum_freq + freq <= total_freq / 2:
                sum_freq += freq
                split_index = i + 1
            else:
                break
        
        # Рекурсивное кодирование левой и правой частей
        self._shannon_fano(items[:split_index], prefix + "0")
        self._shannon_fano(items[split_index:], prefix + "1")
    
    def print_code_table(self, text):
        """Вывод таблицы кодов Шеннона-Фано"""
        if not self.codes:
            self.build_tree(text)
        
        print("\n" + "="*60)
        print("ТАБЛИЦА КОДОВЫХ ПОСЛЕДОВАТЕЛЬНОСТЕЙ (Шеннон-Фано)")
        print("="*60)
        print(f"{'Символ':<15} {'Код':<20} {'Длина кода':<15}")
        print("-"*60)
        
        for char, code in sorted(self.codes.items(), key=lambda x: x[1]):
            display_char = char if char != ' ' else 'пробел'
            if char == '\n':
                display_char = '\\n'
            print(f"{display_char:<15} {code:<20} {len(code):<15}")
        
        print("="*60)

class CompressionAnalyzer:
    """Класс для анализа сжатия"""
    
    @staticmethod
    def calculate_stats(original_text, encoded_text, codes):
        """Расчет статистики сжатия"""
        if not original_text:
            return {}
        
        original_size = len(original_text) * 8  # в битах
        compressed_size = len(encoded_text)  # уже в битах
        
        # Длина кода (средняя)
        avg_code_length = compressed_size / len(original_text)
        
        # Сжатие символов
        compression_ratio = original_size / compressed_size
        
        # Процент сжатия
        compression_percent = (1 - compressed_size / original_size) * 100
        
        return {
            'original_size': original_size,
            'compressed_size': compressed_size,
            'avg_code_length': avg_code_length,
            'compression_ratio': compression_ratio,
            'compression_percent': compression_percent
        }
    
    @staticmethod
    def print_stats(stats, method_name="Хаффман"):
        """Вывод статистики"""
        print(f"\n{'='*60}")
        print(f"СТАТИСТИКА СЖАТИЯ ({method_name})")
        print(f"{'='*60}")
        print(f"Исходный размер (бит): {stats['original_size']}")
        print(f"Сжатый размер (бит): {stats['compressed_size']}")
        print(f"Длина кода: {stats['avg_code_length']:.2f} бит/символ")
        print(f"Сжатие символов: {stats['compression_ratio']:.2f}")
        print(f"Процент сжатия: {stats['compression_percent']:.2f}%")
        print(f"Коэффициент сжатия r: {stats['compression_ratio']:.2f}")
        print(f"{'='*60}")

def main():
    """Основная функция программы"""
    while True:
        print("\n" + "="*60)
        print("ПРОГРАММА КОДИРОВАНИЯ МЕТОДОМ ХАФФМАНА")
        print("="*60)
        print("1. Ввести текст с клавиатуры")
        print("2. Загрузить текст из файла")
        print("3. Выход")
        
        choice = input("Выберите действие: ").strip()
        
        text = ""
        if choice == "1":
            print("Введите текст (для завершения введите пустую строку):")
            lines = []
            while True:
                line = input()
                if line == "" and len(lines) > 0 and lines[-1] == "":
                    break
                lines.append(line)
            text = "\n".join(lines[:-1]) if lines else ""
        
        elif choice == "2":
            filename = input("Введите имя файла: ").strip()
            try:
                with open(filename, 'r', encoding='utf-8') as file:
                    text = file.read()
                print(f"Файл загружен успешно. Размер: {len(text)} символов")
            except FileNotFoundError:
                print("Файл не найден!")
                continue
            except Exception as e:
                print(f"Ошибка при чтении файла: {e}")
                continue
        
        elif choice == "3":
            print("Программа завершена.")
            break
        
        else:
            print("Неверный выбор!")
            continue
        
        if not text:
            print("Текст пуст!")
            continue
        
        # Кодирование методом Хаффмана
        huffman = HuffmanCoding()
        huffman.build_tree(text)
        huffman.generate_codes()
        
        # Вывод дерева
        huffman.print_tree()
        
        # Вывод таблицы кодов
        huffman.print_code_table()
        
        # Кодирование
        encoded_text = huffman.encode(text)
        print(f"\nЗакодированная информация (первые 200 символов):")
        print(encoded_text[:200] + ("..." if len(encoded_text) > 200 else ""))
        
        # Статистика Хаффмана
        huffman_stats = CompressionAnalyzer.calculate_stats(text, encoded_text, huffman.codes)
        CompressionAnalyzer.print_stats(huffman_stats, "Хаффман")
        
        # Сравнение с Шенноном-Фано
        print("\n" + "="*60)
        print("СРАВНИТЕЛЬНАЯ ХАРАКТЕРИСТИКА")
        print("="*60)
        
        shannon = ShannonFanoCoding()
        shannon.build_tree(text)
        shannon.print_code_table(text)
        
        # Кодирование Шенноном-Фано для сравнения
        encoded_shannon = ""
        for char in text:
            if char in shannon.codes:
                encoded_shannon += shannon.codes[char]
        
        shannon_stats = CompressionAnalyzer.calculate_stats(text, encoded_shannon, shannon.codes)
        CompressionAnalyzer.print_stats(shannon_stats, "Шеннон-Фано")
        
        # Сравнение
        print("\nСРАВНЕНИЕ МЕТОДОВ:")
        print(f"Хаффман - сжатие: {huffman_stats['compression_ratio']:.2f}, процент: {huffman_stats['compression_percent']:.2f}%")
        print(f"Шеннон-Фано - сжатие: {shannon_stats['compression_ratio']:.2f}, процент: {shannon_stats['compression_percent']:.2f}%")
        
        # Вывод в файл по желанию
        save_choice = input("\nСохранить закодированные данные в файл? (y/n): ").strip().lower()
        if save_choice == 'y':
            filename = input("Введите имя файла для сохранения: ").strip()
            try:
                with open(filename, 'w', encoding='utf-8') as file:
                    file.write(encoded_text)
                print(f"Данные сохранены в файл {filename}")
            except Exception as e:
                print(f"Ошибка при сохранении: {e}")

if __name__ == "__main__":
    main()