from pydantic import BaseModel, Field

applications = []


class Application(BaseModel):
    application_id: str = Field(
        min_length=1,
        max_length=10,
        description="申请id"

    )
    user_name: str = Field(min_length=1,
                           max_length=10,
                           description="申请用户名")
    amount: float = Field(ge=0)
    status: int = Field(default=0, ge=0)

try:
    application = Application(application_id="789",user_name="zs",amount=-7,status=-5)
    applications.append(application)
except Exception as ex:
    print(f"{type(ex).__name__}:{ex}")

