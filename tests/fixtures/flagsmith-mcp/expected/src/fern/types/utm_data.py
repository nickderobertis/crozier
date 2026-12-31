

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UtmData(UniversalBaseModel):
    utm_source: typing.Optional[str] = None
    utm_medium: typing.Optional[str] = None
    utm_campaign: typing.Optional[str] = None
    utm_term: typing.Optional[str] = None
    utm_content: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
