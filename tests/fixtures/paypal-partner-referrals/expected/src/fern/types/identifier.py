

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identifier_type import IdentifierType


class Identifier(UniversalBaseModel):
    """
    The bank account ID. An ID with `ROUTING_NUMBER_1` is required.
    """

    type: typing.Optional[IdentifierType] = pydantic.Field(default=None)
    """
    The bank account ID type.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The value of account identifier.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
