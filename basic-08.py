ch_data = input("請輸入國文成績:")
math_data = input("請輸入數學成績:")
eng_data = input("請輸入英文成績:")
print(f"{ch_data}:{math_data}:{eng_data}")
# print(type(ch_data)) 輸出會發現是str型態
sum = int(ch_data) + int(math_data) + int(eng_data) # 手動轉型
print(f"總分={sum}")
avg = sum / 3 # 在python就不用再轉型，會自己轉型成float
# avg = float(sum) / 3 # 也可以這樣寫
# print(avg)
print(f"成績加總：{sum}，平均成績={avg:.3f}") # :.3f 代表小數點後保留三位
