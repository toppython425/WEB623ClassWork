from pickle_difficult import DoubleLinkedList, pickle_obj, unpickle_obj

if __name__ == '__main__':
    # double_ll = DoubleLinkedList()
    # double_ll.insert_at_head('data_01')
    # double_ll.insert_at_head('data_00')
    # double_ll.insert_at_tail('data_02')
    # double_ll.insert_at_tail('data_03')
    # double_ll.print_ll_from_head()
    # print(double_ll)
    # pickle_obj(double_ll, 'pickled_data.pkl')
    unpickled_ll = unpickle_obj('pickled_data.pkl')
    print(unpickled_ll)
    unpickled_ll.print_ll_from_head()
