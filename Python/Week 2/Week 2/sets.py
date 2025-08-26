# student_id = {112, 113, 113, 114, 115, 15, 115, 114, 115, 116, 117, 118}
# print('Student ID:', student_id)

# empty_set = { }
# print('data type of empty_set:', type(empty_set))

# student_id = {112, 113, 113, 114, 115, 15, 115, 114, 115, 116, 117, 118}
# print('Initial Student ID:', student_id)

# student_id.add(119)
# print('Updated Student ID:', student_id)

# student_id = {112, 113, 113, 114, 115, 15, 115, 114, 115, 116, 117, 118}
# student_index = {'001', '002', '003', '004'}
# student_id.update(student_index)
# print('Student Information:', student_id)

# student_id = {112, 113, 113, 114, 115, 15, 115, 114, 115, 116, 117, 118}
# print('Initial Student ID:', student_id)

# removedvalue = student_id.discard(113)
# print('Student Information:', student_id)

# student_id = {112, 113, 113, 114, 115, 15, 115, 114, 115, 116, 117, 118}
# for student_id in student_id:
#     print(student_id)

student_id_one = {112, 113, 113, 114, 115, 15, 115, 114, 115, 116, 117, 118}
student_id_two = {119, 113, 113, 214, 115, 415, 115, 114, 115, 516, 117, 218}
#print('Student ID:', student_id_one.union(student_id_two))
#print('Student ID:', student_id_one.intersection(student_id_two))
#print('Student ID:', student_id_one.symmetric_difference(student_id_two))

if student_id_two == student_id_one:
    print("Set A and B are equal")
else:
    print("Set A and B are not equal")