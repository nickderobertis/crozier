

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .title_snapshot_title_source import TitleSnapshotTitleSource


class TitleSnapshot(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    title: str
    title_source: typing_extensions.Annotated[
        TitleSnapshotTitleSource, FieldMetadata(alias="titleSource"), pydantic.Field(alias="titleSource")
    ]
    title_revision: typing_extensions.Annotated[
        int, FieldMetadata(alias="titleRevision"), pydantic.Field(alias="titleRevision")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
