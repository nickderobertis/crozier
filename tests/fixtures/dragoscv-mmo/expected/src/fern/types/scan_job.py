

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .scan_job_kind import ScanJobKind
from .scan_job_origin import ScanJobOrigin
from .scan_job_status import ScanJobStatus


class ScanJob(UniversalBaseModel):
    id: str
    folder: str
    kind: ScanJobKind
    status: ScanJobStatus
    discovered: int
    scanned: int
    errored: int
    current_file: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="currentFile"), pydantic.Field(alias="currentFile")
    ] = None
    total: int = pydantic.Field()
    """
    -1 while discovering.
    """

    started_at: typing_extensions.Annotated[int, FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")]
    finished_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="finishedAt"), pydantic.Field(alias="finishedAt")
    ] = None
    error: typing.Optional[str] = None
    tracks: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    videos: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    origin: ScanJobOrigin

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
