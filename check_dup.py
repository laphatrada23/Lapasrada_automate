# กำหนดข้อมูลจากโจทย์
list_a = [1, 2, 3, 5, 6, 8, 9]
list_b = [3, 2, 1, 5, 6, 0]

# หาจุดที่ซ้ำกัน (Intersection)
duplicates = list(set(list_a) & set(list_b))

# duplicates = [item for item in list_a if item in list_b]

# แสดงผลลัพธ์
print(f"List A: {list_a}")
print(f"List B: {list_b}")
print(f"รายการที่ซ้ำกัน: {duplicates}")