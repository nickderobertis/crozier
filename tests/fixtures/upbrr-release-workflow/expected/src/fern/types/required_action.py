

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .correction_confirmation import CorrectionConfirmation
from .required_action_id import RequiredActionId
from .required_action_kind import RequiredActionKind
from .required_action_option import RequiredActionOption
from .required_action_status import RequiredActionStatus
from .tracker_id import TrackerId
from .workflow_external_effect_kind import WorkflowExternalEffectKind
from .workflow_revision import WorkflowRevision


class RequiredAction(UniversalBaseModel):
    allows_free_text: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowsFreeText"), pydantic.Field(alias="allowsFreeText")
    ] = None
    correction_confirmation: typing_extensions.Annotated[
        typing.Optional[CorrectionConfirmation],
        FieldMetadata(alias="correctionConfirmation"),
        pydantic.Field(alias="correctionConfirmation"),
    ] = None
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    effect_kind: typing_extensions.Annotated[
        typing.Optional[WorkflowExternalEffectKind],
        FieldMetadata(alias="effectKind"),
        pydantic.Field(alias="effectKind"),
    ] = None
    effect_scope_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="effectScopeId"), pydantic.Field(alias="effectScopeId")
    ] = None
    expires_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")
    ] = None
    id: RequiredActionId
    kind: RequiredActionKind
    options: typing.Optional[typing.List[RequiredActionOption]] = None
    prompt: str
    status: RequiredActionStatus
    tracker_id: typing_extensions.Annotated[
        typing.Optional[TrackerId], FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ] = None
    workflow_revision: typing_extensions.Annotated[
        WorkflowRevision, FieldMetadata(alias="workflowRevision"), pydantic.Field(alias="workflowRevision")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
