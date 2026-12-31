

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_artifact_kind import MediaArtifactKind
from .screenshot_purpose import ScreenshotPurpose
from .workflow_resource_ref import WorkflowResourceRef


class MediaAttachment(UniversalBaseModel):
    disc_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="discId"), pydantic.Field(alias="discId")
    ] = None
    kind: MediaArtifactKind
    order: typing.Optional[int] = None
    purpose: ScreenshotPurpose
    resource: WorkflowResourceRef

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
