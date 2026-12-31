

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Error(UniversalBaseModel):
    """
    Standard error envelope. `error` is a human-readable sentence, **not** a
    stable machine code — branch on the HTTP status, not on the string.
    A few routes add extra structured fields alongside it; those are
    documented on the operation that returns them.
    """

    error: str = pydantic.Field()
    """
    Human-readable message. Not stable across releases.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
