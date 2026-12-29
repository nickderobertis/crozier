

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CNameTarget(UniversalBaseModel):
    host: str
    value: str
    required: bool = pydantic.Field()
    """
    Denotes whether this CNAME target is required to be set in order for the domain to be considered deployed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
