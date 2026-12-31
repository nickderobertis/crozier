

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiMonetizationUsage(UniversalBaseModel):
    properties: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Map of custom properties related to monetization usage
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
