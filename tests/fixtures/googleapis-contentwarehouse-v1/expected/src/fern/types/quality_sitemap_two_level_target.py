

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_sitemap_target import QualitySitemapTarget


class QualitySitemapTwoLevelTarget(UniversalBaseModel):
    first_level_target: typing_extensions.Annotated[
        typing.Optional[QualitySitemapTarget],
        FieldMetadata(alias="firstLevelTarget"),
        pydantic.Field(alias="firstLevelTarget"),
    ] = None
    second_level_target: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySitemapTarget]],
        FieldMetadata(alias="secondLevelTarget"),
        pydantic.Field(alias="secondLevelTarget"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
