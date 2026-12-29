

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trusted_authorities_query_type import TrustedAuthoritiesQueryType


class TrustedAuthoritiesQuery(UniversalBaseModel):
    type: TrustedAuthoritiesQueryType = pydantic.Field()
    """
    Type of trusted authority mechanism
    """

    values: typing.List[str] = pydantic.Field()
    """
    Array of trusted authority identifiers
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
