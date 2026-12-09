

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .named_crs_properties import NamedCrsProperties
from .named_crs_type import NamedCrsType


class NamedCrs(UniversalBaseModel):
    type: NamedCrsType
    properties: NamedCrsProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
