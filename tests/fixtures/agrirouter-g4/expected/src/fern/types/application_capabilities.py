

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApplicationCapabilities(UniversalBaseModel):
    can_send: typing.List[str] = pydantic.Field()
    """
    Message types this application can send.
    """

    can_receive: typing.List[str] = pydantic.Field()
    """
    Message types this application can receive.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
