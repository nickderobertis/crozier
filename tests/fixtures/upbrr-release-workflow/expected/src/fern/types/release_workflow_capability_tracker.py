

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_capability_field import ReleaseWorkflowCapabilityField
from .tracker_capability_descriptor import TrackerCapabilityDescriptor
from .tracker_id import TrackerId


class ReleaseWorkflowCapabilityTracker(UniversalBaseModel):
    capabilities: TrackerCapabilityDescriptor
    config_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[ReleaseWorkflowCapabilityField]],
        FieldMetadata(alias="configFields"),
        pydantic.Field(alias="configFields"),
    ] = None
    configured: bool
    default: bool
    display_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ]
    id: TrackerId

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
