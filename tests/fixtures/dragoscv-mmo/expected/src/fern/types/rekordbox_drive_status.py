

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RekordboxDriveStatus(UniversalBaseModel):
    has_classic: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hasClassic"), pydantic.Field(alias="hasClassic")
    ]
    has_device_library_plus: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hasDeviceLibraryPlus"), pydantic.Field(alias="hasDeviceLibraryPlus")
    ]
    has_one_library: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hasOneLibrary"), pydantic.Field(alias="hasOneLibrary")
    ]
    has_contents: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hasContents"), pydantic.Field(alias="hasContents")
    ]
    track_count: typing_extensions.Annotated[int, FieldMetadata(alias="trackCount"), pydantic.Field(alias="trackCount")]
    db_bytes: typing_extensions.Annotated[int, FieldMetadata(alias="dbBytes"), pydantic.Field(alias="dbBytes")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
