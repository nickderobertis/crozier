

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_id import TrackerId
from .workflow_fingerprint import WorkflowFingerprint


class TrackerRuntimeEntry(UniversalBaseModel):
    config_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="configFingerprint"), pydantic.Field(alias="configFingerprint")
    ]
    configuration_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="configurationVersion"), pydantic.Field(alias="configurationVersion")
    ]
    configured: bool
    default: bool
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
