

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .release_snapshot_id import ReleaseSnapshotId
from .workflow_revision import WorkflowRevision


class ReleaseSnapshotRef(UniversalBaseModel):
    id: ReleaseSnapshotId
    revision: WorkflowRevision

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
