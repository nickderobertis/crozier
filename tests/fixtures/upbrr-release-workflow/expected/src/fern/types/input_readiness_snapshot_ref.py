

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .input_readiness_snapshot_id import InputReadinessSnapshotId
from .workflow_revision import WorkflowRevision


class InputReadinessSnapshotRef(UniversalBaseModel):
    id: InputReadinessSnapshotId
    revision: WorkflowRevision

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
