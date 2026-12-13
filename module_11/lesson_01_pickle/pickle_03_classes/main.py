from pickle_03_classes import Pickler, UnPickler
from module_11.lesson_01_pickle.pickle_02_difficult.pickle_difficult import DoubleLinkedList

if __name__ == '__main__':
    pickler_4 = Pickler(protocol=4)
    pickler_5 = Pickler(protocol=5)

    my_ll = DoubleLinkedList()
    my_ll.insert_at_head('Барсик_01')
    my_ll.insert_at_head('Снежок_00')
    my_ll.insert_at_tail('Франц_02')

    my_ll = pickler_4.pickle_data_to_string(my_ll)
    print(my_ll)
    my_ll = UnPickler.unpickle_data(my_ll)
    my_ll.print_ll_from_head()
    print()

    pickler_5.pickle_data_to_file('ll_pickle.cats', my_ll)
    my_ll_ff = UnPickler.unpickle_file('ll_pickle.cats')
    my_ll_ff.print_ll_from_tail()
