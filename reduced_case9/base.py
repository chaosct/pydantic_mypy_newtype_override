from pydantic import BaseModel


class Base(BaseModel):
    attrs: dict[str, bool]
