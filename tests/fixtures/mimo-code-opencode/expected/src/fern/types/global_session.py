

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .global_session_prompt import GlobalSessionPrompt
from .global_session_revert import GlobalSessionRevert
from .global_session_share import GlobalSessionShare
from .global_session_summary import GlobalSessionSummary
from .global_session_time import GlobalSessionTime
from .global_session_title_source import GlobalSessionTitleSource
from .permission_ruleset import PermissionRuleset
from .project_summary import ProjectSummary


class GlobalSession(UniversalBaseModel):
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
    summary: typing.Optional[GlobalSessionSummary] = None
    share: typing.Optional[GlobalSessionShare] = None
    title: str
    title_source: typing_extensions.Annotated[
        GlobalSessionTitleSource, FieldMetadata(alias="titleSource"), pydantic.Field(alias="titleSource")
    ]
    title_revision: typing_extensions.Annotated[
        int, FieldMetadata(alias="titleRevision"), pydantic.Field(alias="titleRevision")
    ]
    version: str
    time: GlobalSessionTime
    permission: typing.Optional[PermissionRuleset] = None
    prompt: typing.Optional[GlobalSessionPrompt] = None
    revert: typing.Optional[GlobalSessionRevert] = None
    project: typing.Optional[ProjectSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
