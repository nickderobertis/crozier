

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .required_action_id import RequiredActionId
from .upload_dry_run_result_ref import UploadDryRunResultRef
from .workflow_fingerprint import WorkflowFingerprint


class UploadApproval(UniversalBaseModel):
    action_id: typing_extensions.Annotated[
        RequiredActionId, FieldMetadata(alias="actionId"), pydantic.Field(alias="actionId")
    ]
    dry_run: typing_extensions.Annotated[
        UploadDryRunResultRef, FieldMetadata(alias="dryRun"), pydantic.Field(alias="dryRun")
    ]
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
