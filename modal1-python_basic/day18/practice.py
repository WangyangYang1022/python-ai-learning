with open('demo.text','w',encoding='utf-8') as file:
    file.write("这是我的第一个文件")

with open('demo.text','a',encoding='utf-8') as file:
    file.write("\n这是第二行数据")
