import json


class Airplane:
    def __init__(self, model, seats, plane_range):
        self.__model = model
        self.__seats = seats
        self.__plane_range = plane_range

    def get_model(self):
        return self.__model

    def get_seats(self):
        return self.__seats

    def get_plane_range(self):
        return self.__plane_range

    def display_airplane_props(self):
        print(
            f'airplane model: {self.get_model()} has {self.get_seats()} available seats '
            f'and has {self.get_plane_range()} km max distance flight'
        )


class PlaneJSONAdapter:
    @classmethod
    def to_json(cls, obj: Airplane):
        if isinstance(obj, Airplane):
            return json.dumps({
                'model': obj.get_model(),
                'seats': obj.get_seats(),
                'plane_range': obj.get_plane_range(),
                'ClassName': obj.__class__.__name__,
                'methods': {
                    'get_model': obj.get_model(),
                    'get_seats': obj.get_seats(),
                    'get_plane_range': obj.get_plane_range(),
                    'display_airplane_props': f'displayed data: {
                    f'"airplane model: {obj.get_model()} has {obj.get_seats()} available seats '
                    f'and has {obj.get_plane_range()} km max distance flight"'

                    }'
                }
            }, ensure_ascii=False, indent=4)
        raise TypeError(f"Wrong object type: {type(obj).__name__}")

    @classmethod
    def from_json(cls, obj_data):
        obj = json.loads(obj_data)
        try:
            model = obj['model']
            seats = obj['seats']
            obj_range = obj['plane_range']
            plane_obj = Airplane(model, seats, obj_range)
            return plane_obj
        except AttributeError:
            print(f'Wrong structure or wrong class')
            return None


if __name__ == '__main__':
    plane = Airplane('Boeing 737-200', 110, 4000)
    plane_json = PlaneJSONAdapter.to_json(plane)
    with open(r'json_files\plane_data.json', 'w', encoding='utf-8') as file:
        file.write(plane_json)
    print(plane_json)
    print()
    plane_python = PlaneJSONAdapter.from_json(plane_json)
    plane_python.display_airplane_props()
