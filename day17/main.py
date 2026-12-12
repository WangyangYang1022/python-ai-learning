import application_utils

from application_utils import get_statusname
application={'name':'zs','status':5,'filetype':'bab'}

# filetype_result=application_utils.get_application_type(application.get('filetype'))
# print(filetype_result)


# print(get_statusname(application.get('status')))

if __name__=='__main__':
    print(get_statusname(application.get('status')))