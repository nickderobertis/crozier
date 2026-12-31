

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_client import ReleaseWorkflowUploadClient
from .release_workflow_upload_descriptions import ReleaseWorkflowUploadDescriptions
from .release_workflow_upload_duplicates import ReleaseWorkflowUploadDuplicates
from .release_workflow_upload_execution import ReleaseWorkflowUploadExecution
from .release_workflow_upload_image_hosting import ReleaseWorkflowUploadImageHosting
from .release_workflow_upload_media import ReleaseWorkflowUploadMedia
from .release_workflow_upload_preparation import ReleaseWorkflowUploadPreparation
from .release_workflow_upload_source import ReleaseWorkflowUploadSource
from .release_workflow_upload_torrent import ReleaseWorkflowUploadTorrent
from .release_workflow_upload_trackers import ReleaseWorkflowUploadTrackers
from .release_workflow_upload_unattended import ReleaseWorkflowUploadUnattended
from .workflow_authority import WorkflowAuthority


class CreateReleaseWorkflowUploadRequest(UniversalBaseModel):
    authority: typing.Optional[WorkflowAuthority] = None
    client: typing.Optional[ReleaseWorkflowUploadClient] = None
    descriptions: typing.Optional[ReleaseWorkflowUploadDescriptions] = None
    duplicates: typing.Optional[ReleaseWorkflowUploadDuplicates] = None
    execution: typing.Optional[ReleaseWorkflowUploadExecution] = None
    image_hosting: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadImageHosting],
        FieldMetadata(alias="imageHosting"),
        pydantic.Field(alias="imageHosting"),
    ] = None
    media: typing.Optional[ReleaseWorkflowUploadMedia] = None
    preparation: typing.Optional[ReleaseWorkflowUploadPreparation] = None
    source: ReleaseWorkflowUploadSource
    torrent: typing.Optional[ReleaseWorkflowUploadTorrent] = None
    trackers: typing.Optional[ReleaseWorkflowUploadTrackers] = None
    unattended: typing.Optional[ReleaseWorkflowUploadUnattended] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
