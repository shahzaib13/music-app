from pydantic import BaseModel

class User(BaseModel):
    #TODO: implement user pydantic schema which we use overall the project
    pass

#TODO: Also make there request model ( which data we get as request)
#TODO: Also make there response model ( which data we give back as response)

# this is important because we get password in request but we don't return password in response