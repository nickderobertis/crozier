

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContactChannel(UniversalBaseModel):
    """
    ContactChannel model
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    The key of the contact channel
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value of the contact channel
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
