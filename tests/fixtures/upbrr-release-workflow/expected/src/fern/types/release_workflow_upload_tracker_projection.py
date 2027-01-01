

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_tracker_config import ReleaseWorkflowUploadTrackerConfig
from .release_workflow_upload_tracker_site import ReleaseWorkflowUploadTrackerSite
from .workflow_patchstring import WorkflowPatchstring


class ReleaseWorkflowUploadTrackerProjection(UniversalBaseModel):
    additional_names: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Optional[str]]],
        FieldMetadata(alias="additionalNames"),
        pydantic.Field(alias="additionalNames"),
    ] = None
    config: typing.Optional[ReleaseWorkflowUploadTrackerConfig] = None
    questionnaire: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    site: typing.Optional[ReleaseWorkflowUploadTrackerSite] = None
    upload_release_name: typing_extensions.Annotated[
        typing.Optional[WorkflowPatchstring],
        FieldMetadata(alias="uploadReleaseName"),
        pydantic.Field(alias="uploadReleaseName"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
