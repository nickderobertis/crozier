

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_client_firstname import CreateClientFirstname
from .create_client_lastname import CreateClientLastname
from .create_client_mobile import CreateClientMobile


class CreateClient(UniversalBaseModel):
    username: str
    email: str
    mobile: typing.Optional[CreateClientMobile] = None
    firstname: typing.Optional[CreateClientFirstname] = None
    lastname: typing.Optional[CreateClientLastname] = None
    password: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
