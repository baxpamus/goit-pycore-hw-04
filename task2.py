def get_cats_info(path: str):
    result = []
    with open(f'{path}', 'r') as file:
        for i in file.readlines():
            uuid, name , age = i.strip().split(',')
            result.append({'id': uuid, 'name': name, 'age': int(age)})
    return result

cats_info = get_cats_info("cats.txt")
print(cats_info)