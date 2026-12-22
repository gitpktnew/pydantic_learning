from pydantic import BaseModel, ConfigDict,Field, Strict, ValidationError
from datetime import datetime, UTC
from functools import partial

class student(BaseModel):
    model_config = ConfigDict(strict=True)
    name: str
    email: str
    age: int = Field(gt=21)
    address: list[str] = Field(default_factory=list)
    admisson_date: datetime = Field(default_factory=partial(datetime.now, tz=UTC))

from uuid import uuid4
y = lambda: uuid4().hex
print(y())



