

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BlurayPlaybackSpec(UniversalBaseModel):
    region: typing_extensions.Annotated[str, FieldMetadata(alias="Region"), pydantic.Field(alias="Region")]
    region_notes: typing_extensions.Annotated[
        str, FieldMetadata(alias="RegionNotes"), pydantic.Field(alias="RegionNotes")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
