

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_duplicate_disposition import ReleaseWorkflowDuplicateDisposition
from .tracker_id import TrackerId


class ReleaseWorkflowUploadDuplicates(UniversalBaseModel):
    allow_upload: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerId]], FieldMetadata(alias="allowUpload"), pydantic.Field(alias="allowUpload")
    ] = None
    check_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="checkCount"), pydantic.Field(alias="checkCount")
    ] = None
    on_evidence: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowDuplicateDisposition],
        FieldMetadata(alias="onEvidence"),
        pydantic.Field(alias="onEvidence"),
    ] = None
    remote_check: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="remoteCheck"), pydantic.Field(alias="remoteCheck")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
