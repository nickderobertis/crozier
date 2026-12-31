

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_id import TrackerId
from .workflow_fingerprint import WorkflowFingerprint


class RenderedDescription(UniversalBaseModel):
    content_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="contentFingerprint"), pydantic.Field(alias="contentFingerprint")
    ]
    group_key: typing_extensions.Annotated[str, FieldMetadata(alias="groupKey"), pydantic.Field(alias="groupKey")]
    rendered: str
    source: str
    tracker_ids: typing_extensions.Annotated[
        typing.List[TrackerId], FieldMetadata(alias="trackerIds"), pydantic.Field(alias="trackerIds")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
