

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RateLimit(UniversalBaseModel):
    """
    The rate limit that uses GCRA algorithm (a variant of the leaky bucket algorithm that supports bursts).
    """

    quota: int = pydantic.Field()
    """
    Rate limiting quota that allowed in every period.
    """

    period: int = pydantic.Field()
    """
    Rate limiting period in seconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
