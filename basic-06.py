#!/usr/bin/python     
#coding=utf-8

tuple = ('abcd', 786 , 2.23, 'john', 70.2, 786, 786)
tinylist = (123, 'jon')
print(tuple) # 輸出完整元組
print(tuple[0]) # 輸出元組的第一個元素
print(tuple[1:3]) # 輸出第二個至第三個的元素
print(tuple[2:]) # 輸出從第三個開始至元組末尾的所有元素
print(tinylist * 2) # 輸出元組兩次
print(tuple + tinylist) # 打印組合的元組

#走訪
print("..........get elements...........")
print(tuple[2])
for element in tuple:
    print(element)

# tuple（元組）和 list（串列）在 Python 中都是用來存放多筆資料的序列型別，兩者最核心的差異在於內容是否可以修改：list 是可變的（Mutable），而 tuple 是不可變的（Immutable）。
