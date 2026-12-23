class File:
    def __init__(self,name,amount,status):
        self.name=name
        self.amount=amount
        self.status=status
        self.files=['a.pdf','b.pdf',' c.pdf']

    def get_status(self):
        dict_status={5:'不予受理',6:'予以受理',7:'补正'}
        return dict_status.get(self.status,'未知状态')

    def add_file(self,new_file):
        if not new_file:
            print("新增文件不存在")
            return
        for my_file in self.files:
            if my_file==new_file:
                print("新增文件已存在")
                return
        self.files.append(new_file)
        print("新增成功")
        return

    def check_file(self):
        required_file=['a.pdf','b.pdf','c.pdf','e.pdf']
        missing_file=[file2 for file2 in required_file if file2 not in self.files]
        if not missing_file:
            print("文件核实成功，不缺少相关文件")
            return
        print("缺少如下相关文件")
        for index,mi_file in enumerate(missing_file,start=1):
            print(f'缺少的第{index}个文件是：{mi_file}')

        return




file=File('zs',25,5)


file.add_file('e.pdf')
print(file.files)

file.check_file()