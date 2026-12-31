

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .return_created_client_address import ReturnCreatedClientAddress
from .return_created_client_firstname import ReturnCreatedClientFirstname
from .return_created_client_id import ReturnCreatedClientId
from .return_created_client_lastname import ReturnCreatedClientLastname
from .return_created_client_mobile import ReturnCreatedClientMobile
from .return_created_client_status import ReturnCreatedClientStatus


class ReturnCreatedClient(UniversalBaseModel):
    id: typing.Optional[ReturnCreatedClientId] = None
    jwt: typing.Optional[str] = None
    status: typing.Optional[ReturnCreatedClientStatus] = None
    username: typing.Optional[str] = None
    email: typing.Optional[str] = None
    mobile: typing.Optional[ReturnCreatedClientMobile] = None
    firstname: typing.Optional[ReturnCreatedClientFirstname] = None
    lastname: typing.Optional[ReturnCreatedClientLastname] = None
    password: typing.Optional[str] = None
    address: typing.Optional[ReturnCreatedClientAddress] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
