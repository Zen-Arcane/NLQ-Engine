from  pydantic import BaseModel


class Region(BaseModel):

    region_name:str
    #zone:str

    class Config:
        from_attributes = True