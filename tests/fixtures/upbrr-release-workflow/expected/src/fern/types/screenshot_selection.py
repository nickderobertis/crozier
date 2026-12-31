

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ScreenshotSelection(UniversalBaseModel):
    disc_id: typing_extensions.Annotated[str, FieldMetadata(alias="DiscID"), pydantic.Field(alias="DiscID")]
    frame: typing_extensions.Annotated[int, FieldMetadata(alias="Frame"), pydantic.Field(alias="Frame")]
    index: typing_extensions.Annotated[int, FieldMetadata(alias="Index"), pydantic.Field(alias="Index")]
    source: typing_extensions.Annotated[str, FieldMetadata(alias="Source"), pydantic.Field(alias="Source")]
    timestamp_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="TimestampSeconds"), pydantic.Field(alias="TimestampSeconds")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
