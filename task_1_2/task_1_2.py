import os

def make_cookbook(fname: str) -> dict:
    """Cоздает из файла список рецептов в словаре"""
    cook_book = dict()
    structure = ['ingredient_name', 'quantity', 'measure']
    fpath = os.path.join(os.getcwd(), fname)
    with open(fpath, 'r', encoding='utf-8') as f:
        for line in f: 
            if line != '\n' and not any(map(str.isdigit, line)): # если в строке нет цифры, то название блюда
                dish = line.strip() 
                cook_book.update({dish: []}) # название в пустой словарь
                for i in range(int(f.readline())): # к-во элементов в словаре
                    item = f.readline().strip().replace(" ", "").split('|') # элементы в список
                    item[1] = int(item[1]) # ко-во в число
                    cook_book[dish].append(dict(zip(structure, item))) # добавить в словарь
    return cook_book

def get_shop_list_by_dishes(dishes: list, person_count: int) -> dict:
    """Расчёт кол-ва ингредиентов по кол-ву людей"""
    shopping_dict = dict() # создаем словарь для покупок
    for dish in dishes: # перебираем блюда
        if dish in cook_book: # есть ли блюдо в словаре
            for item in cook_book[dish]: # перебираем ингредиенты блюда
                if item['ingredient_name'] in shopping_dict:
                    shopping_dict[item['ingredient_name']]['quantity'] += item['quantity'] * person_count # если есть, то прибавляем кол-во
                else:
                    shopping_dict[item['ingredient_name']] = {'measure': item['measure'], 'quantity': item['quantity'] * person_count} # если нет, то создаем
        else:
            print('Блюда нет в списке')
            break
    return shopping_dict

cook_book = make_cookbook('recipes.txt')
shop_dict = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)

print(shop_dict)
