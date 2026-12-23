from pathlib import Path

# new_path=Path('uploads/2026-12-13/APP001')
# new_path.mkdir(parents=True,exist_ok=True)
#
pdf_file=Path('uploads/2026-12-13/APP001/申请表2.pdf')
# pdf_name=pdf_file.name
# print(pdf_name)
#
# flag=pdf_file.exists()
# if flag:
#     print('文件存在')
# else:
#     pdf_file.touch(exist_ok=True)
# print(type(pdf_name))
# print(pdf_file.suffix)
# print(pdf_file.stem)
# print(pdf_file.suffixes)

pdf_file.write_text('789我的天啊',encoding='utf-8')

uploads_file=Path('uploads')
for file in uploads_file.iterdir():
    print(file.name)
    print(type(file.name))

for file in uploads_file.glob('*.pdf'):
    print(file)


for file in uploads_file.rglob('*.pdf'):
    print(file)


print(uploads_file.parent)
print(uploads_file.parents)
