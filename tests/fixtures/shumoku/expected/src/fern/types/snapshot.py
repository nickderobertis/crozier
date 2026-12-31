

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .snapshot_status import SnapshotStatus


class Snapshot(UniversalBaseModel):
    status: SnapshotStatus
    status_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusMessage"), pydantic.Field(alias="statusMessage")
    ] = None
    captured_at: typing_extensions.Annotated[
        float, FieldMetadata(alias="capturedAt"), pydantic.Field(alias="capturedAt")
    ]
    graph: typing.Optional[typing.Dict[str, typing.Any]] = None
    warnings: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
