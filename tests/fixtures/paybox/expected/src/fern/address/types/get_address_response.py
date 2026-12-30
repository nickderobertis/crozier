

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.address_type import AddressType
from .get_address_response_status import GetAddressResponseStatus


class GetAddressResponse(UniversalBaseModel):
    status: typing.Optional[GetAddressResponseStatus] = None
    address: typing.Optional[AddressType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
