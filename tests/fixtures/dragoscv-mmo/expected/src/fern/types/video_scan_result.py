

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_file import VideoFile


class VideoScanResult(UniversalBaseModel):
    files: typing.List[VideoFile]
    roots_scanned: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="rootsScanned"),
        pydantic.Field(alias="rootsScanned", description="Roots answered from the registry."),
    ]
    """
    Roots answered from the registry.
    """

    pending_roots: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="pendingRoots"),
        pydantic.Field(
            alias="pendingRoots", description="Roots with no registered files yet; a scan job was enqueued for each."
        ),
    ] = None
    """
    Roots with no registered files yet; a scan job was enqueued for each.
    """

    job_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="jobIds"),
        pydantic.Field(
            alias="jobIds", description="Scan job ids (one per pending root), pollable via `/scan/jobs/{id}`."
        ),
    ] = None
    """
    Scan job ids (one per pending root), pollable via `/scan/jobs/{id}`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
