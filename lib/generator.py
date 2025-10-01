import random


class Generator:
    base_set_count = 3
    def __init__(self, char_set):
        if char_set and len(char_set) >= Generator.base_set_count:
            self.char_set = char_set
        else:
            self.char_set = ['@', '#', '$', '%', '^', '&', '*']
    def generate(self, set_count):
        temp_array = []

        for i in range(set_count):
            temp_array.append(self.char_set[random.randint(0, len(self.char_set) - 1)])

        return temp_array