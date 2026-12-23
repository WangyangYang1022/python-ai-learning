from data_check import (check_application_id,check_amount,check_file,check_status)

from data_storage import save_applications

def add_application(application,applications):

    application_id=application.get('application_id')
    check,message=check_application_id(application_id,applications)
    if not check:
        return False,message

    check,message=check_amount(application.get('amount'))
    if not check:
        return False,message

    applications.append(application)

    save_applications(applications)

    return True,'新增成功'

def show_all_application(applications):
    return applications

def query_by_application_id (ids,applications):
    for application in applications:
        if application.get('application_id')==ids:
            return application
    return None
def change_status(ids,new_status,applications):

    check, message = check_status(new_status)

    if not check:
        return False, message
    for application in applications:
        if application.get('application_id')==ids:
            application['status']=message
            save_applications(applications)
            return True,'修改成功'
    return False,'修改失败'

def check_files(application):

    materials = application.get("materials", [])

    valid, missing_materials = check_file(materials)

    if valid:
        return True, "材料齐全"

    return False, missing_materials
