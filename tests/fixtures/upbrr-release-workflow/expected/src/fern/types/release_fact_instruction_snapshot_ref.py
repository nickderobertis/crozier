

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .release_fact_instruction_snapshot_id import ReleaseFactInstructionSnapshotId
from .workflow_revision import WorkflowRevision


class ReleaseFactInstructionSnapshotRef(UniversalBaseModel):
    id: ReleaseFactInstructionSnapshotId
    revision: WorkflowRevision

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
