

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .permission_ruleset import PermissionRuleset
from .session_prompt import SessionPrompt
from .session_revert import SessionRevert
from .session_share import SessionShare
from .session_summary import SessionSummary
from .session_time import SessionTime
from .session_title_source import SessionTitleSource


class Session(UniversalBaseModel):
    id: str
    slug: str
    project_id: typing_extensions.Annotated[str, FieldMetadata(alias="projectID"), pydantic.Field(alias="projectID")]
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceID"), pydantic.Field(alias="workspaceID")
    ] = None
    directory: str
    parent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentID"), pydantic.Field(alias="parentID")
    ] = None
    context_from: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contextFrom"), pydantic.Field(alias="contextFrom")
    ] = None
    context_watermark: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contextWatermark"), pydantic.Field(alias="contextWatermark")
    ] = None
    summary: typing.Optional[SessionSummary] = None
    share: typing.Optional[SessionShare] = None
    title: str
    title_source: typing_extensions.Annotated[
        SessionTitleSource, FieldMetadata(alias="titleSource"), pydantic.Field(alias="titleSource")
    ]
    title_revision: typing_extensions.Annotated[
        int, FieldMetadata(alias="titleRevision"), pydantic.Field(alias="titleRevision")
    ]
    version: str
    time: SessionTime
    permission: typing.Optional[PermissionRuleset] = None
    prompt: typing.Optional[SessionPrompt] = None
    revert: typing.Optional[SessionRevert] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
