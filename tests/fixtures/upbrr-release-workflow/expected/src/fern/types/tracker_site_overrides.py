

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tik_overrides import TikOverrides


class TrackerSiteOverrides(UniversalBaseModel):
    tik: typing_extensions.Annotated[TikOverrides, FieldMetadata(alias="TIK"), pydantic.Field(alias="TIK")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
