from pydantic import BaseModel, PositiveInt, Field, ValidationError, ConfigDict
import json

class UserOne(BaseModel):
    id: PositiveInt    # required
    name: str = 'John Doe'    # not strictly required. Has default value
    
    model_config = ConfigDict(str_max_length=20)


def test_verify_user_data():
    data = {'id': 1, "name": "hsdgfhgd sd"}
    # user = User(**data)
    user = UserOne.model_validate(data)
    print(user.model_dump())
    assert user.id == 1,  "id validation failed"
    assert user.name == "hsdgfhgd sd", "name validation failed"

def test_verify_json_string():
    data = '{"id": 11, "name": "uyi rkwe  werkhwe"}'
    user = UserOne.model_validate_json(data)
    print(user.model_dump())
    assert user.id == 11,  "id validation failed"
    assert user.name == "uyi rkwe  werkhwe", "name validation failed"    


class Jobs(BaseModel):
    age: int | None = None
    dept: str
    salary: int

    model_config = ConfigDict(strict=True, extra="allow")

def test_job_seeker():
    data = '{"age": 25, "dept": "tax", "salary": 453453}'
    emp1 = Jobs.model_validate_json(data)
    print(emp1)
    data = '{"age": 25, "dept": "tax", "salary": 453453, "name": "ghsdf werw"}'
    emp2 = Jobs.model_validate_json(data)
    print(emp2)
    assert emp2.__pydantic_extra__ == {"name": "ghsdf werw"}

# nested models
class UserName(BaseModel):
    first_name: str
    last_name: str | None = None

class Job(BaseModel):
    type: str
    dept: str
    salary: PositiveInt

class User(BaseModel):
    name: UserName
    job: list[Job]

class Users(BaseModel):
    users: list[User]

def test_user_with_job():
    data = '''{
    "name":{"first_name": "trssgfdg", "last_name": "ieuriwes"},
    "job":
    [
    {"type": "whitecollar", "dept": "fintech", "salary": 473465},
    {"type": "bluecollar", "dept": "aerospace", "salary": 567567}
    ]
    }'''
    user = User.model_validate_json(data)
    print(user.model_dump())
    assert user.name.first_name == "trssgfdg"
    assert user.job[0].dept == "fintech"

# data in json format
def test_users_with_jobs_json():
    data = '''{"users":[
    {
        "name":{"first_name": "trssgfdg", "last_name": "ieuriwes"},
        "job":
        [
            {"type": "whitecollar", "dept": "fintech", "salary": 473465},
            {"type": "bluecollar", "dept": "aerospace", "salary": 567567}
        ]
    },
    {
        "name":{"first_name": "qweqw", "last_name": "yuiyu"},
        "job":
        [
            {"type": "whitecollar", "dept": "sdet", "salary": 434534},
            {"type": "bluecollar", "dept": "steel", "salary": 345355},
            {"type": "bluecollar", "dept": "auto", "salary": 464566}
        ]
    }       
    ]}'''
    users = Users.model_validate_json(data)
    print(users.model_dump())
    assert users.users[1].job[2].dept == "auto"

# data in python dictionary format
def test_users_with_jobs_python():
    data = {"users":[
    {
        "name":{"first_name": "trssgfdg", "last_name": "ieuriwes"},
        "job":
        [
            {"type": "whitecollar", "dept": "fintech", "salary": 473465},
            {"type": "bluecollar", "dept": "aerospace", "salary": 567567}
        ]
    },
    {
        "name":{"first_name": "qweqw", "last_name": "yuiyu"},
        "job":
        [
            {"type": "whitecollar", "dept": "sdet", "salary": 434534},
            {"type": "bluecollar", "dept": "steel", "salary": 345355},
            {"type": "bluecollar", "dept": "auto", "salary": 464566}
        ]
    }       
    ]}
    users = Users.model_validate(data)
    print(users.model_dump())
    assert users.users[1].job[2].dept == "auto"