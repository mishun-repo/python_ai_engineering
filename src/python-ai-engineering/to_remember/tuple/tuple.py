names = ("Windows", "iOS", "Linux")
version = (11, 24, 17)

## checking type
single_value = (1, )
not_a_tuple = (1)
not_a_tuple_2 = ("not_a_tuple_2")
print(str(type(single_value)) + " " + str(type(not_a_tuple)) + " " + str(type(not_a_tuple_2)))

## checking unpacking
test_info = ("TC-001", "Loading Check", "High")
test_id , test_name , test_priority = test_info
print(test_id + " " + test_name  + " " +  test_priority)

## checking idenpotency
data = ([1, 2], "test")
data[0].append(3)
print(data)