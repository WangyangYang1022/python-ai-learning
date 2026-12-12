from ..common.constants import STATUS_MAP

def get_status_name(status:int)->str:
    """
    获取实际状态
    :param status:
    :return:
    """
    return STATUS_MAP.get(status,"未知状态")

def create_application(name:str,id_:str,amount:float,status:int)->dict:
    """
    创建申请用户信息
    :param name:
    :param id_:
    :param amount:
    :param status:
    :return:
    """
    return {'name':name,'id':id_,'amount':amount,'status':status}

def print_application(application:dict):
    """
    打印申请信息
    :param application:
    :return:
    """
    print("===========打印申请信息==============")
    print("申请人：",application.get('name'))
    print("申请人ID:",application.get('id'))
    print("申请人薪资：",application.get('amount'))
    print("申请状态：",get_status_name(application.get('status')))