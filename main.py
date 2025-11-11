#1 - misol
def merge_dictionaries():
    n1 = int(input("Birinchi lug'atdagi juftliklar sonini kiriting: "))
    dict1 = {}
    for _ in range(n1):
        key = input("Kalitni kiriting: ")
        value = input("Qiymatni kiriting: ")
        dict1[key] = value

    n2 = int(input("Ikkinchi lug'atdagi juftliklar sonini kiriting: "))
    dict2 = {}
    for _ in range(n2):
        key = input("Kalitni kiriting: ")
        value = input("Qiymatni kiriting: ")
        dict2[key] = value

    return {**dict1, **dict2}


merged_dict = merge_dictionaries()
print("Birlashtirilgan lug'at:", merged_dict)

#2 - misol
def max_value_key():
    n = int(input("Lug'atdagi juftliklar sonini kiriting: "))
    my_dict = {}
    for _ in range(n):
        key = input("Kalitni kiriting: ")
        value = int(input("Qiymatni kiriting: "))
        my_dict[key] = value
    return max(my_dict, key=my_dict.get)


max_key = max_value_key()
print("Eng katta qiymatga ega kalit:", max_key)

#3 - misol
def swap_key_value():
    n = int(input("Lug'atdagi juftliklar sonini kiriting: "))
    my_dict = {}
    for _ in range(n):
        key = input("Kalitni kiriting: ")
        value = input("Qiymatni kiriting: ")
        my_dict[key] = value
    return {value: key for key, value in my_dict.items()}

swapped_dict = swap_key_value()
print("Teskari lug'at:", swapped_dict)


#4 - misol
def even_values():
    n = int(input("Lug'atdagi juftliklar sonini kiriting: "))
    my_dict = {}
    for _ in range(n):
        key = input("Kalitni kiriting: ")
        value = int(input("Qiymatni kiriting: "))
        my_dict[key] = value
    return {key: value for key, value in my_dict.items() if value % 2 == 0}


even_dict = even_values()
print("Juft qiymatli kalitlar:", even_dict)

#5 - misol
def longest_key():
    n = int(input("Lug'atdagi juftliklar sonini kiriting: "))
    my_dict = {}
    for _ in range(n):
        key = input("Kalitni kiriting: ")
        value = input("Qiymatni kiriting: ")
        my_dict[key] = value
    return max(my_dict, key=len)


longest = longest_key()
print("Eng uzun kalit:", longest)

