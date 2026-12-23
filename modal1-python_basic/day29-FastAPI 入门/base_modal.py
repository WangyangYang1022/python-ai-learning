from pydantic import BaseModel


class ApplicationModal(BaseModel):
    application_id: str
    user_name: str
    status: int
