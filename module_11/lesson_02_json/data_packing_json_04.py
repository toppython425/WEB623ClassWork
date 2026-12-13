import json
from json import JSONDecodeError


class MyCat:
    def __init__(self, name, age, gender):
        self._name = name
        self._age = age
        self._gender = gender

    @property
    def name(self):
        return self._name

    @property
    def age(self):
        return self._age

    @property
    def gender(self):
        return self._gender

    @classmethod
    def cat_to_json(cls, obj):
        if isinstance(obj, MyCat):
            result = {}
            result['obj_data'] = {
                'protected_name': obj.name,
                'protected_age': obj.age,
                'protected_gender': obj.gender
            }
            result['ClassName'] = obj.__class__.__name__
            result['methods'] = {
                'property_name': obj.name,
                'property_age': obj.age,
                'property_gender': obj.gender
            }
            return result
        raise TypeError(f'Объект неподходящего класса: {obj.__class__.__name__}')


if __name__ == '__main__':
    my_cat = MyCat('Франц', 4, 'Самец')
    json_data = json.dumps(my_cat, default=MyCat.cat_to_json, ensure_ascii=False)
    print(json_data)

    try:
        with open(r'json_files\my_cat_class.json', 'w', encoding='utf-8') as fh:
            json.dump(my_cat, fh,
                      default=MyCat.cat_to_json,
                      ensure_ascii=False, indent=2)
    except FileNotFoundError:
        print('Проверьте путь для записи файла')
    except TypeError as ex:
        print(type(ex).__name__, ex)

    try:
        with open(r'json_files\my_cat_class.json', 'r', encoding='utf-8') as fh:
            python_cat = json.load(fh)
    except FileNotFoundError:
        print('Файл не найден')
    except JSONDecodeError:
        print('Ошибка декодирования файла!')
    except Exception as ex:
        print(f'Ошибка: {type(ex).__name__} >> {ex}')
    else:
        print(python_cat)
        obj_data = python_cat['obj_data']
        my_cat_obj = MyCat(obj_data['protected_name'], obj_data['protected_age'], obj_data['protected_gender'])
        print(my_cat_obj.name)
