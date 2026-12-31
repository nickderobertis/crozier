

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RouteManifestProgressBucket(UniversalBaseModel):
    accepted_removal: typing_extensions.Annotated[
        int, FieldMetadata(alias="acceptedRemoval"), pydantic.Field(alias="acceptedRemoval")
    ]
    key: str
    label: str
    legacy_next: typing_extensions.Annotated[int, FieldMetadata(alias="legacyNext"), pydantic.Field(alias="legacyNext")]
    migrated: int
    percent_complete: typing_extensions.Annotated[
        float, FieldMetadata(alias="percentComplete"), pydantic.Field(alias="percentComplete")
    ]
    remaining: int
    terminal: int
    total: int
    unknown_status: typing_extensions.Annotated[
        int, FieldMetadata(alias="unknownStatus"), pydantic.Field(alias="unknownStatus")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
