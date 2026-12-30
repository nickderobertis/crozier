

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .call import Call
from .text import Text


class ContactHistory(UniversalBaseModel):
    """
    Contains history of all calls and texts addressed to a given contact
    """

    calls: typing.Optional[typing.List[Call]] = pydantic.Field(default=None)
    """
    List of Call objects addressed to a given contact
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a contact
    """

    texts: typing.Optional[typing.List[Text]] = pydantic.Field(default=None)
    """
    List of Text objects addressed to a given contact
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
