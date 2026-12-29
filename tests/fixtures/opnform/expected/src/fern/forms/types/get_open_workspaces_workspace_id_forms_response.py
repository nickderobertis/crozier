

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.form_list_item import FormListItem
from .get_open_workspaces_workspace_id_forms_response_links import GetOpenWorkspacesWorkspaceIdFormsResponseLinks
from .get_open_workspaces_workspace_id_forms_response_meta import GetOpenWorkspacesWorkspaceIdFormsResponseMeta


class GetOpenWorkspacesWorkspaceIdFormsResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[FormListItem]] = None
    links: typing.Optional[GetOpenWorkspacesWorkspaceIdFormsResponseLinks] = None
    meta: typing.Optional[GetOpenWorkspacesWorkspaceIdFormsResponseMeta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
