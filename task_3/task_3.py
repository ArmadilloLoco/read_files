import os


def make_file_dict(fpath: str, extension: str) -> dict:
    '''Создать словарь с количеством сторок для каждого файла в папке'''     
    file_list = [f for f in os.listdir(fpath) if f.endswith(extension)] # создать список файлов 
    linecount_dict = dict()
    
    for file in file_list: # перебираем файлы 
        with open(file, 'r', encoding='utf-8') as f:  # открыть файл для чтения
            count = 0 
            for line in f.readlines(): # считаем строки в файле
                count += 1 
        linecount_dict.update({file: count}) # пишем результат в словарь 
    return linecount_dict 

def sort_and_merge_files(fdict: dict, result_file: str): 
    '''Отсортировать результат и записать в один файл''' 
    if os.path.isfile(result_file): # удалить файл результата, если он уже существует
        os.remove(result_file) 
        fdict.pop(result_file) # убрать его из словаря

    sorted_fdict = sorted(fdict.items(), key=lambda x: x[1]) # отсортировать по кол-ву строк 
    with open(result_file, 'a', encoding='utf-8') as fr: # открыть файл результата для записи
        for pair in sorted_fdict: #  перебор файлов
            intro = f'{pair[0]}\n{pair[1]}\n' # служебная информация
            with open(pair[0], 'r', encoding='utf-8') as f: #  взять текст из файла
                fcontent = f.read() 
            fr.write(intro + fcontent + '\n') # собрать текст для добавления в файл результата
    return print(f'Результат сохранён в {result_file}')


fdict = make_file_dict(os.getcwd(), '.txt')
sort_and_merge_files(fdict, 'result.txt')