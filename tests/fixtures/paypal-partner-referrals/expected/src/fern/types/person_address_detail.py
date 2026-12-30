

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .address_portable import AddressPortable
from .person_address_type import PersonAddressType


class PersonAddressDetail(AddressPortable):
    type: PersonAddressType = pydantic.Field()
    """
    The address type under which this is classified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
