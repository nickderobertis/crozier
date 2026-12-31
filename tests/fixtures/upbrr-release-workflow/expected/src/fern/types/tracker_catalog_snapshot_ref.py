

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tracker_catalog_snapshot_id import TrackerCatalogSnapshotId
from .workflow_revision import WorkflowRevision


class TrackerCatalogSnapshotRef(UniversalBaseModel):
    id: TrackerCatalogSnapshotId
    revision: WorkflowRevision

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
