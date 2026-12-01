# 宣告
print(".........1.........")
list_data = ['abcd', 786, 2.23, 'john', 70.2, 786, 786] #串列
print(list_data)        
tinylist = [123, 'joy']
print(tinylist)    
print(list_data[0])          # 索引值0
print(list_data[1:3])        # 索引值1~2
print(list_data[2:])         # 索引值2~最後
print(tinylist * 2)          # 串列重複
print(list_data + tinylist)   # 串列合併
print(".........2.........")
# update
print(list_data)
list_data[2] = "aaaa"  # 更新索引值2的元素
print(list_data)
# delete
print(".........3.........")
print(list_data)
del list_data[1]  # 刪除索引值1的元素
print(list_data)
# append
print(".........4.........")
print(list_data)
list_data.append('dddd')  # 新增元素
print(list_data)
# insert
print(".........5.........")
print(list_data)
list_data.insert(1, 'eeee')  # 在索引值1的位置插入元素
print(list_data)   
# 走訪
print(".........6.........")
print(list_data[2]) #只是印出來，沒拿到真的資料
for item in list_data:  # for 後面叫甚麼
    print(f"curent item: {item}")  # {} 裡面就要叫一樣的