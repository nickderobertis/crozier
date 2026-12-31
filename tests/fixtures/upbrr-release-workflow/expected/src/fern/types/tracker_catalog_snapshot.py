

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_catalog_descriptor import TrackerCatalogDescriptor
from .tracker_catalog_snapshot_id import TrackerCatalogSnapshotId
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_revision import WorkflowRevision


class TrackerCatalogSnapshot(UniversalBaseModel):
    catalog_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="catalogVersion"), pydantic.Field(alias="catalogVersion")
    ]
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    fingerprint: WorkflowFingerprint
    id: TrackerCatalogSnapshotId
    revision: WorkflowRevision
    trackers: typing.List[TrackerCatalogDescriptor]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
