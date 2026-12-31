

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_tracker_projection import ReleaseWorkflowUploadTrackerProjection
from .tracker_id import TrackerId


class ReleaseWorkflowUploadTrackerInput(UniversalBaseModel):
    projection: ReleaseWorkflowUploadTrackerProjection
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
