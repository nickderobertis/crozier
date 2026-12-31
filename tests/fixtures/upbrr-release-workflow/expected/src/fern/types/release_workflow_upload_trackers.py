

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_tracker_projection import ReleaseWorkflowUploadTrackerProjection
from .tracker_id import TrackerId


class ReleaseWorkflowUploadTrackers(UniversalBaseModel):
    default_projection: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadTrackerProjection],
        FieldMetadata(alias="defaultProjection"),
        pydantic.Field(alias="defaultProjection"),
    ] = None
    include: typing.Optional[typing.List[TrackerId]] = None
    projection: typing.Optional[typing.Dict[str, ReleaseWorkflowUploadTrackerProjection]] = None
    remove: typing.Optional[typing.List[TrackerId]] = None
    source_ids: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]], FieldMetadata(alias="sourceIds"), pydantic.Field(alias="sourceIds")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
