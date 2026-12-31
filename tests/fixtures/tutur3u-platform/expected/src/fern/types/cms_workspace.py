

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cms_workspace_workspace_members_item import CmsWorkspaceWorkspaceMembersItem


class CmsWorkspace(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    avatar_url: typing.Optional[str] = None
    logo_url: typing.Optional[str] = None
    personal: typing.Optional[bool] = None
    created_at: typing.Optional[dt.datetime] = None
    workspace_members: typing.Optional[typing.List[CmsWorkspaceWorkspaceMembersItem]] = None
    tier: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
