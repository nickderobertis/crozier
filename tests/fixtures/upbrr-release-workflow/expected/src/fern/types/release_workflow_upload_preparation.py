

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_client_search import ReleaseWorkflowUploadClientSearch
from .release_workflow_upload_facts import ReleaseWorkflowUploadFacts
from .release_workflow_upload_policy import ReleaseWorkflowUploadPolicy


class ReleaseWorkflowUploadPreparation(UniversalBaseModel):
    client_search: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadClientSearch],
        FieldMetadata(alias="clientSearch"),
        pydantic.Field(alias="clientSearch"),
    ] = None
    confirm_rescan: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="confirmRescan"), pydantic.Field(alias="confirmRescan")
    ] = None
    facts: typing.Optional[ReleaseWorkflowUploadFacts] = None
    force: typing.Optional[bool] = None
    policy: typing.Optional[ReleaseWorkflowUploadPolicy] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
