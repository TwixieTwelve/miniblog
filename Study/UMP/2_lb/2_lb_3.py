from collections import Counter
import math

class Node:
    """Класс узла дерева Хаффмана"""
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
        self.code = ''
    
    def __repr__(self):
        return f"({self.char if self.char else '#'}:{self.freq})"

class HuffmanCoding:
    """Класс для кодирования методом Хаффмана"""
    
    def __init__(self):
        self.codes = {}
        self.reverse_codes = {}
        self.tree_root = None
    
    def build_tree(self, text):
        """
        Построение дерева Хаффмана
        """
        if not text:
            return None
        
        # Подсчет частот символов
        frequency = Counter(text)
        
        # Обработка случая с одним символом
        if len(frequency) == 1:
            char = list(frequency.keys())[0]
            self.codes[char] = "0"
            self.reverse_codes["0"] = char
            self.tree_root = Node(char, frequency[char])
            return self.tree_root
        
        # ЕДИНСТВЕННЫЙ ВЫЗОВ СОРТИРОВКИ
        sorted_items = sorted(frequency.items(), key=lambda x: x[1])
        
        # Создание начальных узлов
        nodes = [Node(char, freq) for char, freq in sorted_items]
        
        # Построение дерева
        while len(nodes) > 1:
            # Берем два узла с наименьшими частотами
            left = nodes.pop(0)
            right = nodes.pop(0)
            
            # Создаем родительский узел
            parent = Node(None, left.freq + right.freq)
            parent.left = left
            parent.right = right
            
            # Вставляем родительский узел с сохранением порядка
            inserted = False
            for i in range(len(nodes)):
                if nodes[i].freq >= parent.freq:
                    nodes.insert(i, parent)
                    inserted = True
                    break
            if not inserted:
                nodes.append(parent)
        
        self.tree_root = nodes[0]
        return self.tree_root
    
    def generate_codes(self, node=None, code=""):
        """Генерация кодов для символов"""
        if node is None:
            node = self.tree_root
            if node is None:
                return
        
        # Для случая с одним символом
        if node.left is None and node.right is None:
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
        
        try:
            encoded = "".join(self.codes[char] for char in text)
            return encoded
        except KeyError as e:
            print(f"Ошибка: символ {e} не найден в таблице кодов")
            return ""
    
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
            print("\n" + "="*60)
            print("ДЕРЕВО ХАФФМАНА")
            print("="*60)
            if node is None:
                print("Пустое дерево")
                return
        
        if node.char is not None:
            char_display = self._format_char(node.char)
            print(f"{prefix}{'└── ' if not is_left else '├── '}{char_display} (частота: {node.freq})")
        else:
            print(f"{prefix}{'└── ' if not is_left else '├── '}Внутренний узел (частота: {node.freq})")
            prefix += "    " if not is_left else "│   "
            if node.left:
                self.print_tree(node.left, prefix, True)
            if node.right:
                self.print_tree(node.right, prefix, False)
    
    def print_code_table(self):
        """Вывод таблицы кодов"""
        print("\n" + "="*70)
        print("ТАБЛИЦА КОДОВЫХ ПОСЛЕДОВАТЕЛЬНОСТЕЙ (Хаффман)")
        print("="*70)
        print(f"{'№':<5} {'Символ':<15} {'Код':<20} {'Длина кода':<12} {'Частота':<10}")
        print("-"*70)
        
        # Получаем частоты из дерева
        frequencies = self._get_frequencies()
        
        # Сортируем по длине кода для красивого вывода
        sorted_codes = sorted(self.codes.items(), key=lambda x: (len(x[1]), x[0]))
        
        for i, (char, code) in enumerate(sorted_codes, 1):
            display_char = self._format_char(char)
            freq = frequencies.get(char, 0)
            print(f"{i:<5} {display_char:<15} {code:<20} {len(code):<12} {freq:<10}")
        
        print("="*70)
    
    def _format_char(self, char):
        """Форматирование символа для вывода"""
        if char == ' ':
            return 'пробел'
        elif char == '\n':
            return '\\n'
        elif char == '\t':
            return '\\t'
        elif char == '\r':
            return '\\r'
        else:
            return f"'{char}'"
    
    def _get_frequencies(self):
        """Получение частот символов из дерева"""
        frequencies = {}
        
        def traverse(node):
            if node is None:
                return
            if node.char is not None:
                frequencies[node.char] = node.freq
            else:
                traverse(node.left)
                traverse(node.right)
        
        traverse(self.tree_root)
        return frequencies

class ShannonFanoCoding:
    """Класс для кодирования методом Шеннона-Фано"""
    
    def __init__(self):
        self.codes = {}
    
    def build_tree(self, text):
        """Построение дерева Шеннона-Фано"""
        if not text:
            return None
        
        # Подсчет частот символов
        frequency = Counter(text)
        
        # Обработка случая с одним символом
        if len(frequency) == 1:
            char = list(frequency.keys())[0]
            self.codes[char] = "0"
            return self.codes
        
        # Сортировка по убыванию частоты
        sorted_items = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
        
        self._shannon_fano(sorted_items, "")
        return self.codes
    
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
        
        # Если разделение не удалось (все частоты в одной группе)
        if split_index == 0 or split_index >= len(items):
            split_index = len(items) // 2
            if split_index == 0:
                split_index = 1
        
        # Рекурсивное кодирование левой и правой частей
        self._shannon_fano(items[:split_index], prefix + "0")
        self._shannon_fano(items[split_index:], prefix + "1")
    
    def print_code_table(self, text):
        """Вывод таблицы кодов Шеннона-Фано"""
        if not self.codes:
            self.build_tree(text)
        
        print("\n" + "="*70)
        print("ТАБЛИЦА КОДОВЫХ ПОСЛЕДОВАТЕЛЬНОСТЕЙ (Шеннон-Фано)")
        print("="*70)
        print(f"{'№':<5} {'Символ':<15} {'Код':<20} {'Длина кода':<12}")
        print("-"*70)
        
        frequency = Counter(text)
        sorted_codes = sorted(self.codes.items(), key=lambda x: (len(x[1]), x[0]))
        
        for i, (char, code) in enumerate(sorted_codes, 1):
            display_char = self._format_char(char)
            freq = frequency.get(char, 0)
            print(f"{i:<5} {display_char:<15} {code:<20} {len(code):<12} (частота: {freq})")
        
        print("="*70)
    
    def _format_char(self, char):
        """Форматирование символа для вывода"""
        if char == ' ':
            return 'пробел'
        elif char == '\n':
            return '\\n'
        elif char == '\t':
            return '\\t'
        elif char == '\r':
            return '\\r'
        else:
            return f"'{char}'"

class CompressionAnalyzer:
    """Класс для анализа сжатия"""
    
    @staticmethod
    def calculate_stats(original_text, encoded_text, codes):
        """Расчет статистики сжатия"""
        if not original_text:
            return {}
        
        original_size = len(original_text) * 8  # в битах
        compressed_size = len(encoded_text) if encoded_text else 0  # уже в битах
        
        # Длина кода (средняя)
        avg_code_length = compressed_size / len(original_text) if original_text and compressed_size > 0 else 0
        
        # Сжатие символов
        compression_ratio = original_size / compressed_size if compressed_size > 0 else 1
        
        # Процент сжатия
        compression_percent = (1 - compressed_size / original_size) * 100 if original_size > 0 and compressed_size > 0 else 0
        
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
        print(f"\n{'='*70}")
        print(f"СТАТИСТИКА СЖАТИЯ ({method_name})")
        print(f"{'='*70}")
        print(f"Исходный размер (бит): {stats['original_size']}")
        print(f"Сжатый размер (бит): {stats['compressed_size']}")
        print(f"Длина кода: {stats['avg_code_length']:.2f} бит/символ")
        print(f"Сжатие символов: {stats['compression_ratio']:.2f}")
        print(f"Процент сжатия: {stats['compression_percent']:.2f}%")
        print(f"Коэффициент сжатия r: {stats['compression_ratio']:.2f}")
        print(f"{'='*70}")

def main():
    """Основная функция программы"""
    while True:
        print("\n" + "="*70)
        print("ПРОГРАММА КОДИРОВАНИЯ МЕТОДОМ ХАФФМАНА")
        print("="*70)
        print("1. Ввести текст с клавиатуры")
        print("2. Загрузить текст из файла")
        print("3. Использовать пример (6 одинаковых символов 'ф')")
        print("4. Выход")
        
        choice = input("Выберите действие: ").strip()
        
        text = ""
        if choice == "1":
            print("Введите текст (для завершения введите пустую строку):")
            lines = []
            while True:
                line = input()
                if not line:  # Пустая строка
                    break
                lines.append(line)
            text = "\n".join(lines)
            
        elif choice == "2":
            filename = input("Введите имя файла: ").strip()
            try:
                with open(filename, 'r', encoding='utf-8') as file:
                    text = file.read()
                print(f"✅ Файл загружен успешно. Размер: {len(text)} символов")
            except FileNotFoundError:
                print("❌ Файл не найден!")
                continue
            except Exception as e:
                print(f"❌ Ошибка при чтении файла: {e}")
                continue
        
        elif choice == "3":
            text = "фффффф"  # 6 одинаковых символов 'ф'
            print(f"📝 Используется пример: \"{text}\" (6 одинаковых символов 'ф')")
        
        elif choice == "4":
            print("👋 Программа завершена.")
            break
        
        else:
            print("❌ Неверный выбор!")
            continue
        
        if not text:
            print("⚠️ Текст пуст!")
            continue
        
        print(f"\n📊 Исходный текст ({len(text)} символов):")
        print("-" * 50)
        print(text[:200] + ("..." if len(text) > 200 else ""))
        print("-" * 50)
        
        # Кодирование методом Хаффмана
        print("\n🔵 КОДИРОВАНИЕ МЕТОДОМ ХАФФМАНА")
        print("=" * 70)
        
        huffman = HuffmanCoding()
        huffman.build_tree(text)
        huffman.generate_codes()
        
        # Вывод дерева
        huffman.print_tree()
        
        # Вывод таблицы кодов
        huffman.print_code_table()
        
        # Кодирование
        encoded_text = huffman.encode(text)
        print(f"\n📝 Закодированная информация ({len(encoded_text)} бит):")
        print(encoded_text if len(encoded_text) <= 100 else encoded_text[:100] + "...")
        
        # Декодирование для проверки
        decoded_text = huffman.decode(encoded_text)
        print(f"\n✅ Декодированный текст: \"{decoded_text}\"")
        print(f"   Совпадение с оригиналом: {text == decoded_text}")
        
        # Статистика Хаффмана
        huffman_stats = CompressionAnalyzer.calculate_stats(text, encoded_text, huffman.codes)
        CompressionAnalyzer.print_stats(huffman_stats, "Хаффман")
        
        # Кодирование методом Шеннона-Фано
        print("\n🔴 КОДИРОВАНИЕ МЕТОДОМ ШЕННОНА-ФАНО")
        print("=" * 70)
        
        shannon = ShannonFanoCoding()
        shannon.build_tree(text)
        shannon.print_code_table(text)
        
        # Кодирование Шенноном-Фано
        encoded_shannon = ""
        for char in text:
            encoded_shannon += shannon.codes.get(char, "?")
        
        shannon_stats = CompressionAnalyzer.calculate_stats(text, encoded_shannon, shannon.codes)
        CompressionAnalyzer.print_stats(shannon_stats, "Шеннон-Фано")
        
        # Сравнение методов
        print("\n📊 СРАВНИТЕЛЬНАЯ ХАРАКТЕРИСТИКА:")
        print("=" * 70)
        print(f"{'Параметр':<30} {'Хаффман':<20} {'Шеннон-Фано':<20}")
        print("-" * 70)
        print(f"{'Длина кода (бит/символ)':<30} {huffman_stats['avg_code_length']:<20.2f} {shannon_stats['avg_code_length']:<20.2f}")
        print(f"{'Сжатие символов':<30} {huffman_stats['compression_ratio']:<20.2f} {shannon_stats['compression_ratio']:<20.2f}")
        print(f"{'Процент сжатия (%)':<30} {huffman_stats['compression_percent']:<20.2f} {shannon_stats['compression_percent']:<20.2f}")
        print(f"{'Коэффициент r':<30} {huffman_stats['compression_ratio']:<20.2f} {shannon_stats['compression_ratio']:<20.2f}")
        
        # Вывод лучшего метода
        diff = huffman_stats['compression_ratio'] - shannon_stats['compression_ratio']
        if diff > 0.01:
            better = "Хаффман эффективнее"
        elif diff < -0.01:
            better = "Шеннон-Фано эффективнее"
        else:
            better = "Методы примерно равны"
        
        print("-" * 70)
        print(f"🏆 Результат: {better}")
        print("=" * 70)

if __name__ == "__main__":
    main()