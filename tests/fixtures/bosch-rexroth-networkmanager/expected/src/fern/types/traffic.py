

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Traffic(UniversalBaseModel):
    """
    Received and send bytes
    """

    received: typing.Optional[int] = pydantic.Field(default=None)
    """
    Recieved bytes
    """

    sent: typing.Optional[int] = pydantic.Field(default=None)
    """
    Sent bytes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
