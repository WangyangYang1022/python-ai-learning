from models import Application


def validate_name(name: str) -> bool:
    """
    根据用户名 判断用户名是否合理
    :param name:
    :return:
    """
    return bool(name.strip())


def validate_age(age: int) -> bool:
    """
    判断年龄是否在18到60岁之间
    :param age:
    :return:
    """
    if not isinstance(age, int):
        return False

    return 18 <= age <= 60


def validate_files(files: list[str]) -> bool:
    """
    判断是否存在
    判断文件是否为字符串
    :param files:
    :return:
    """

    return bool(files) and all(file.strip() and isinstance(file, str) for file in files)


bool_result = validate_files(['a.pdf', '', 123])
print(bool_result)


def validate_application(application: Application) -> bool:
    """
    :param application: 用户信息
    :return: 所有验证通过返回True
    """
    return (
            validate_name(application['applicant_name'])
            and validate_age(application['age'])
            and validate_files(application['files'])
    )
