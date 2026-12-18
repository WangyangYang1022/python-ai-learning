import argparse

parser=argparse.ArgumentParser(description='这是一个测试案例')
parser.add_argument('--name',type=str,default='张三')
parser.add_argument('--age',default=25,type=int)
parser.add_argument('--date',type=str,default='2026-12-18')



args=parser.parse_args()
print(args.name)
print(args.age)
print(args.date)
