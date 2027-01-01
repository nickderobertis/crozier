

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetMessagesResponseDataContactsValue(UniversalBaseModel):
    """
    The unique ID of the contact.
    """

    name: str = pydantic.Field()
    """
    The name of the contact.
    """

    phone: str = pydantic.Field()
    """
    The phone number of the contact.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
