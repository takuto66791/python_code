print("...........1..........)")
# Dictionary（字典）
# 建立
dict1 = {"name":"John",'code':5734,'dept':'sales'}
print(dict1)
# 再新增
dict1['one'] = "this is one"
print(dict1)
print("...........2..........)")

dict2 = {}
dict2['one'] = "one"
dict2[2] = "two"
print(dict2)

print("...........3..........)")
# 取值
print(dict1["code"])
print(dict2["one"])   
# print(dict1[sample])  # Error(沒有的值會錯誤)
print(dict1.get("sample"))  # None(沒有的值會回傳None)
print(dict1.get("sample","not found"))  # not found(沒有的值會回傳自訂訊息)
print(dict1.get("code","not found"))  # 5734(有的值會回傳該值)

print("...........4..........)")
# 修改
print(dict1)
dict1["name"] = 'Bill'
print("...........5..........)")
print(dict1)
del dict1['name']
print(dict1)

print("...........6..........)")
# 取key，藉由key產生value
for key in dict1:
    # print(key)  # 只印出key
    # print(dict1[key])  # 只印出value
    print(f"{key}->{dict1[key]}")  # 印出key->value

print("...........7..........)")
# 使用items()方法，取得key和value
for item in dict1.items():
    # print(item)  # 印出(key,value)的tuple
    print(f"{item[0]}->{item[1]}")  # 印出key->value 

print("...........8..........)")
# 使用items()方法，取得key和value
for key,value in dict1.items():
    print(f"{key}->{value}")  # 印出key->value   