

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_sync_result import MediaSyncResult


class MediaStatusSync(UniversalBaseModel):
    last_pushed_revision: typing_extensions.Annotated[
        int, FieldMetadata(alias="lastPushedRevision"), pydantic.Field(alias="lastPushedRevision")
    ]
    last: typing.Optional[MediaSyncResult] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
