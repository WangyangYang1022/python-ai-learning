from data_check import (check_status,check_amount,check_application_id)

from application_services  import (add_application,show_all_application,query_by_application_id,change_status,check_file)
from data_storage import (load_applications,save_applications)

def getname_by_status(status):

    dict_status={5:'不予受理',6:'予以通过',7:'材料补正'}
    return dict_status.get(status,'未知状态')
def show_menu():

    print("\n========== 申请材料管理系统 ==========")
    print("1. 新增申请")
    print("2. 查看全部申请")
    print("3. 根据编号查询申请")
    print("4. 修改申请状态")
    print("5. 检查申请材料")
    print("0. 退出系统")

    print("====================================")

def main():
    print('='*10,'系统','='*10)
    applications=load_applications()

    while True:
        show_menu()
        arg = input("请输入操作内容对用的数字：").strip()

        if arg=='1':
        #新增申请
            application_id=input("请输入用户id:").strip()
            application_name = input("请输入用户名:").strip()
            amount = input("请输入用户金额:").strip()
            file = input("请输入文件以,进行分割:")
            files=[n_file.strip() for n_file in file.split(',') if n_file.strip()]

            application={'application_id':application_id,'application_name':application_name,'amount':amount,'status':7,'file':files}

            check,message=add_application(application,applications)

            print(message)

        elif arg=='2':
            # 查看全部申请 展示所有申请记录
            applications=show_all_application(applications)
            if not applications:
                print("当前无数据")

            for index,application in enumerate(applications,start=1):
                print(f"第{index}条申请记录")
                print(f"申请id：{application.get('application_id')}")
                print(f"申请姓名：{application.get('application_name')}")
                print(f"申请金额：{application.get('amount')}")
                print(f"申请状态：{getname_by_status(application.get('status'))}")
                print(f"申请文件：{','.join(application.get('file'))}")

        elif arg == '3':
            # 查询申请
            # 根据申请编号查询
            application_id = input("请输入用户id:").strip()
            application=query_by_application_id(application_id,applications)
            print(f"申请id：{application.get('application_id')}")
            print(f"申请姓名：{application.get('application_name')}")
            print(f"申请金额：{application.get('amount')}")
            print(f"申请状态：{getname_by_status(application.get('status'))}")
        elif arg == '4':
            # 修改状态
            # 修改申请审批状态
            application_id = input("请输入用户id:").strip()
            status = input("请输入用户状态:").strip()
            check,message=change_status(application_id,status,applications)
            if not check:
                print(message)


        elif arg == '5':
            # 材料检查
            # 检查必需材料是否齐全
            application_id = input("请输入申请编号:").strip()
            application = query_by_application_id(application_id, applications)
            if not application:
                print("未查询到数据")
            check,files=check_file(application)
            if not check:
                print("缺少以下材料：")
                for file in files:
                    print("-",file)
            else:
                print(files)
        elif arg == '0':
            break
        else:
            print("输入错误，请重新输入")

if __name__=='__main__':
    main()

