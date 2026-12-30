

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TextAutoReply(UniversalBaseModel):
    """
    CallFire allows you to set up auto reply messages for your numbers CallFire allows you to set up auto reply messages for your numbers and keywords. You can set a general auto reply for anyone who texts your number (keyword). Also you can include a text to match, so that the auto reply would be sent only to those recipients whose texts the matched text
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a text auto reply
    """

    keyword: typing.Optional[str] = pydantic.Field(default=None)
    """
    Setup autoreply for a given keyword
    """

    match: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text to match. If it is set then autoreply will be sent to a person who texted message with matched text. Case insensitive, if parameter is not specified then all texts will be matched
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text message to return as an auto reply
    """

    number: typing.Optional[str] = pydantic.Field(default=None)
    """
    Setup autoreply for a given phone number, E.164 format (11-digit). Example: 12132000384
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
