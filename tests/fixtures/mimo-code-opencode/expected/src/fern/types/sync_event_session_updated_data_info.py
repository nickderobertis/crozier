

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .permission_ruleset import PermissionRuleset
from .sync_event_session_updated_data_info_prompt import SyncEventSessionUpdatedDataInfoPrompt
from .sync_event_session_updated_data_info_revert import SyncEventSessionUpdatedDataInfoRevert
from .sync_event_session_updated_data_info_share import SyncEventSessionUpdatedDataInfoShare
from .sync_event_session_updated_data_info_summary import SyncEventSessionUpdatedDataInfoSummary
from .sync_event_session_updated_data_info_time import SyncEventSessionUpdatedDataInfoTime
from .sync_event_session_updated_data_info_title_source import SyncEventSessionUpdatedDataInfoTitleSource


class SyncEventSessionUpdatedDataInfo(UniversalBaseModel):
    id: typing.Optional[str] = None
    slug: typing.Optional[str] = None
    project_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectID"), pydantic.Field(alias="projectID")
    ] = None
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceID"), pydantic.Field(alias="workspaceID")
    ] = None
    directory: typing.Optional[str] = None
    parent_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="parentID"), pydantic.Field(alias="parentID")
    ] = None
    context_from: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contextFrom"), pydantic.Field(alias="contextFrom")
    ] = None
    context_watermark: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contextWatermark"), pydantic.Field(alias="contextWatermark")
    ] = None
    summary: typing.Optional[SyncEventSessionUpdatedDataInfoSummary] = None
    share: typing.Optional[SyncEventSessionUpdatedDataInfoShare] = None
    title: typing.Optional[str] = None
    title_source: typing_extensions.Annotated[
        typing.Optional[SyncEventSessionUpdatedDataInfoTitleSource],
        FieldMetadata(alias="titleSource"),
        pydantic.Field(alias="titleSource"),
    ] = None
    title_revision: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="titleRevision"), pydantic.Field(alias="titleRevision")
    ] = None
    version: typing.Optional[str] = None
    time: typing.Optional[SyncEventSessionUpdatedDataInfoTime] = None
    permission: typing.Optional[PermissionRuleset] = None
    prompt: typing.Optional[SyncEventSessionUpdatedDataInfoPrompt] = None
    revert: typing.Optional[SyncEventSessionUpdatedDataInfoRevert] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
