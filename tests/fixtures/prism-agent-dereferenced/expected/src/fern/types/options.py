

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Options(UniversalBaseModel):
    """
    The options to use when creating the proof presentation request (e.g., domain, challenge).
    """

    challenge: str = pydantic.Field()
    """
    The challenge should be a randomly generated string.
    """

    domain: str = pydantic.Field()
    """
    The domain value can be any string or URI.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
