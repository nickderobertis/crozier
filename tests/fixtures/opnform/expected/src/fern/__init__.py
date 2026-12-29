



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ExportJobStatus,
        ExportJobStatusStatus,
        Form,
        FormBorderRadius,
        FormCaptchaProvider,
        FormDarkMode,
        FormIntegration,
        FormIntegrationStatus,
        FormListItem,
        FormListItemVisibility,
        FormProperty,
        FormPropertyWidth,
        FormSize,
        FormSubmissionRetentionUnit,
        FormTheme,
        FormVisibility,
        FormWidth,
        IntegrationEvent,
        IntegrationEventStatus,
        Invite,
        InviteRole,
        InviteStatus,
        Submission,
        SubmissionAttribution,
        SubmissionMeta,
        UnprocessableEntityErrorBody,
        UserWorkspaceMember,
        Workspace,
    )
    from .errors import ForbiddenError, NotFoundError, UnauthorizedError, UnprocessableEntityError
    from . import forms, integrations, submissions, workspace_users, workspaces, zapier
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .forms import (
        GetOpenWorkspacesWorkspaceIdFormsResponse,
        GetOpenWorkspacesWorkspaceIdFormsResponseLinks,
        GetOpenWorkspacesWorkspaceIdFormsResponseMeta,
    )
    from .integrations import (
        DeleteOpenFormsFormIntegrationsIntegrationidResponse,
        PostOpenFormsFormIntegrationsRequestData,
        PostOpenFormsFormIntegrationsRequestIntegrationId,
        PostOpenFormsFormIntegrationsRequestStatus,
        PostOpenFormsFormIntegrationsResponse,
        PutOpenFormsFormIntegrationsIntegrationidRequestData,
        PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId,
        PutOpenFormsFormIntegrationsIntegrationidRequestStatus,
        PutOpenFormsFormIntegrationsIntegrationidResponse,
    )
    from .submissions import (
        DeleteOpenFormsIdSubmissionsSubmissionIdResponse,
        GetOpenFormsIdSubmissionsRequestStatus,
        GetOpenFormsIdSubmissionsResponse,
        GetOpenFormsIdSubmissionsResponseLinks,
        GetOpenFormsIdSubmissionsResponseMeta,
        PostFormsSlugAnswerResponse,
        PostOpenFormsIdSubmissionsExportResponse,
        PostOpenFormsIdSubmissionsExportResponseIsAsync,
    )
    from .version import __version__
    from .workspace_users import (
        DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse,
        DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse,
        PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse,
        PostOpenWorkspacesWorkspaceIdUsersAddRequestRole,
        PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole,
    )
    from .workspaces import PostOpenWorkspacesCreateResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeleteOpenFormsFormIntegrationsIntegrationidResponse": ".integrations",
    "DeleteOpenFormsIdSubmissionsSubmissionIdResponse": ".submissions",
    "DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse": ".workspace_users",
    "DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse": ".workspace_users",
    "ExportJobStatus": ".types",
    "ExportJobStatusStatus": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "Form": ".types",
    "FormBorderRadius": ".types",
    "FormCaptchaProvider": ".types",
    "FormDarkMode": ".types",
    "FormIntegration": ".types",
    "FormIntegrationStatus": ".types",
    "FormListItem": ".types",
    "FormListItemVisibility": ".types",
    "FormProperty": ".types",
    "FormPropertyWidth": ".types",
    "FormSize": ".types",
    "FormSubmissionRetentionUnit": ".types",
    "FormTheme": ".types",
    "FormVisibility": ".types",
    "FormWidth": ".types",
    "GetOpenFormsIdSubmissionsRequestStatus": ".submissions",
    "GetOpenFormsIdSubmissionsResponse": ".submissions",
    "GetOpenFormsIdSubmissionsResponseLinks": ".submissions",
    "GetOpenFormsIdSubmissionsResponseMeta": ".submissions",
    "GetOpenWorkspacesWorkspaceIdFormsResponse": ".forms",
    "GetOpenWorkspacesWorkspaceIdFormsResponseLinks": ".forms",
    "GetOpenWorkspacesWorkspaceIdFormsResponseMeta": ".forms",
    "IntegrationEvent": ".types",
    "IntegrationEventStatus": ".types",
    "Invite": ".types",
    "InviteRole": ".types",
    "InviteStatus": ".types",
    "NotFoundError": ".errors",
    "PostFormsSlugAnswerResponse": ".submissions",
    "PostOpenFormsFormIntegrationsRequestData": ".integrations",
    "PostOpenFormsFormIntegrationsRequestIntegrationId": ".integrations",
    "PostOpenFormsFormIntegrationsRequestStatus": ".integrations",
    "PostOpenFormsFormIntegrationsResponse": ".integrations",
    "PostOpenFormsIdSubmissionsExportResponse": ".submissions",
    "PostOpenFormsIdSubmissionsExportResponseIsAsync": ".submissions",
    "PostOpenWorkspacesCreateResponse": ".workspaces",
    "PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse": ".workspace_users",
    "PostOpenWorkspacesWorkspaceIdUsersAddRequestRole": ".workspace_users",
    "PutOpenFormsFormIntegrationsIntegrationidRequestData": ".integrations",
    "PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId": ".integrations",
    "PutOpenFormsFormIntegrationsIntegrationidRequestStatus": ".integrations",
    "PutOpenFormsFormIntegrationsIntegrationidResponse": ".integrations",
    "PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole": ".workspace_users",
    "Submission": ".types",
    "SubmissionAttribution": ".types",
    "SubmissionMeta": ".types",
    "UnauthorizedError": ".errors",
    "UnprocessableEntityError": ".errors",
    "UnprocessableEntityErrorBody": ".types",
    "UserWorkspaceMember": ".types",
    "Workspace": ".types",
    "__version__": ".version",
    "forms": ".forms",
    "integrations": ".integrations",
    "submissions": ".submissions",
    "workspace_users": ".workspace_users",
    "workspaces": ".workspaces",
    "zapier": ".zapier",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AsyncFernApi",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeleteOpenFormsFormIntegrationsIntegrationidResponse",
    "DeleteOpenFormsIdSubmissionsSubmissionIdResponse",
    "DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse",
    "DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse",
    "ExportJobStatus",
    "ExportJobStatusStatus",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "Form",
    "FormBorderRadius",
    "FormCaptchaProvider",
    "FormDarkMode",
    "FormIntegration",
    "FormIntegrationStatus",
    "FormListItem",
    "FormListItemVisibility",
    "FormProperty",
    "FormPropertyWidth",
    "FormSize",
    "FormSubmissionRetentionUnit",
    "FormTheme",
    "FormVisibility",
    "FormWidth",
    "GetOpenFormsIdSubmissionsRequestStatus",
    "GetOpenFormsIdSubmissionsResponse",
    "GetOpenFormsIdSubmissionsResponseLinks",
    "GetOpenFormsIdSubmissionsResponseMeta",
    "GetOpenWorkspacesWorkspaceIdFormsResponse",
    "GetOpenWorkspacesWorkspaceIdFormsResponseLinks",
    "GetOpenWorkspacesWorkspaceIdFormsResponseMeta",
    "IntegrationEvent",
    "IntegrationEventStatus",
    "Invite",
    "InviteRole",
    "InviteStatus",
    "NotFoundError",
    "PostFormsSlugAnswerResponse",
    "PostOpenFormsFormIntegrationsRequestData",
    "PostOpenFormsFormIntegrationsRequestIntegrationId",
    "PostOpenFormsFormIntegrationsRequestStatus",
    "PostOpenFormsFormIntegrationsResponse",
    "PostOpenFormsIdSubmissionsExportResponse",
    "PostOpenFormsIdSubmissionsExportResponseIsAsync",
    "PostOpenWorkspacesCreateResponse",
    "PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse",
    "PostOpenWorkspacesWorkspaceIdUsersAddRequestRole",
    "PutOpenFormsFormIntegrationsIntegrationidRequestData",
    "PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId",
    "PutOpenFormsFormIntegrationsIntegrationidRequestStatus",
    "PutOpenFormsFormIntegrationsIntegrationidResponse",
    "PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole",
    "Submission",
    "SubmissionAttribution",
    "SubmissionMeta",
    "UnauthorizedError",
    "UnprocessableEntityError",
    "UnprocessableEntityErrorBody",
    "UserWorkspaceMember",
    "Workspace",
    "__version__",
    "forms",
    "integrations",
    "submissions",
    "workspace_users",
    "workspaces",
    "zapier",
]
