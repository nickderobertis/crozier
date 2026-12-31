

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tracker_release_projection_set_id import TrackerReleaseProjectionSetId
from .workflow_revision import WorkflowRevision


class TrackerReleaseProjectionSetRef(UniversalBaseModel):
    id: TrackerReleaseProjectionSetId
    revision: WorkflowRevision

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
