from fileinput import filename

from pydantic import BaseModel, Field


class File(BaseModel):
    file_name: str = Field(min_length=1, description="文件名")
    file_type: str = Field(min_length=1, description="文件类型")


class Application(BaseModel):
    application_id: str = Field(min_length=1, max_length=10, description="申请编号")
    user_name: str = Field(min_length=1, max_length=10, description="申请用户名")
    amount: int | float = Field(gt=0, description="申请金额")
    status: int = Field(ge=0, description="申请状态")
    files: list[File] = Field(default_factory=list[File])

try:
    application = Application(application_id="A101", user_name="张三", amount=-22, status=-8,
                          files=[{"file_name": "1", "file_type": "11"}])
except Exception as ex:
    print(f"出错：{type(ex).__name__}:{ex}")
