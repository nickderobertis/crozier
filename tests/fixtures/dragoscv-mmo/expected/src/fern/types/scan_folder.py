

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .folder_kind import FolderKind


class ScanFolder(UniversalBaseModel):
    path: str
    exists: bool
    label: str
    kind: FolderKind
    watch: bool
    watch_active: typing_extensions.Annotated[
        bool, FieldMetadata(alias="watchActive"), pydantic.Field(alias="watchActive")
    ]
    watch_events: typing_extensions.Annotated[
        int, FieldMetadata(alias="watchEvents"), pydantic.Field(alias="watchEvents")
    ]
    watch_error: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="watchError"), pydantic.Field(alias="watchError")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
