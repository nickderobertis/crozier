

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MessageDeltaContentRefusalObject(UniversalBaseModel):
    """
    The refusal content that is part of a message.
    """

    index: int = pydantic.Field()
    """
    The index of the refusal part in the message.
    """

    refusal: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
