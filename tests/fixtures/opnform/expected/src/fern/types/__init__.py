



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .export_job_status import ExportJobStatus
    from .export_job_status_status import ExportJobStatusStatus
    from .form import Form
    from .form_border_radius import FormBorderRadius
    from .form_captcha_provider import FormCaptchaProvider
    from .form_dark_mode import FormDarkMode
    from .form_integration import FormIntegration
    from .form_integration_status import FormIntegrationStatus
    from .form_list_item import FormListItem
    from .form_list_item_visibility import FormListItemVisibility
    from .form_property import FormProperty
    from .form_property_width import FormPropertyWidth
    from .form_size import FormSize
    from .form_submission_retention_unit import FormSubmissionRetentionUnit
    from .form_theme import FormTheme
    from .form_visibility import FormVisibility
    from .form_width import FormWidth
    from .integration_event import IntegrationEvent
    from .integration_event_status import IntegrationEventStatus
    from .invite import Invite
    from .invite_role import InviteRole
    from .invite_status import InviteStatus
    from .submission import Submission
    from .submission_attribution import SubmissionAttribution
    from .submission_meta import SubmissionMeta
    from .unprocessable_entity_error_body import UnprocessableEntityErrorBody
    from .user_workspace_member import UserWorkspaceMember
    from .workspace import Workspace
_dynamic_imports: typing.Dict[str, str] = {
    "ExportJobStatus": ".export_job_status",
    "ExportJobStatusStatus": ".export_job_status_status",
    "Form": ".form",
    "FormBorderRadius": ".form_border_radius",
    "FormCaptchaProvider": ".form_captcha_provider",
    "FormDarkMode": ".form_dark_mode",
    "FormIntegration": ".form_integration",
    "FormIntegrationStatus": ".form_integration_status",
    "FormListItem": ".form_list_item",
    "FormListItemVisibility": ".form_list_item_visibility",
    "FormProperty": ".form_property",
    "FormPropertyWidth": ".form_property_width",
    "FormSize": ".form_size",
    "FormSubmissionRetentionUnit": ".form_submission_retention_unit",
    "FormTheme": ".form_theme",
    "FormVisibility": ".form_visibility",
    "FormWidth": ".form_width",
    "IntegrationEvent": ".integration_event",
    "IntegrationEventStatus": ".integration_event_status",
    "Invite": ".invite",
    "InviteRole": ".invite_role",
    "InviteStatus": ".invite_status",
    "Submission": ".submission",
    "SubmissionAttribution": ".submission_attribution",
    "SubmissionMeta": ".submission_meta",
    "UnprocessableEntityErrorBody": ".unprocessable_entity_error_body",
    "UserWorkspaceMember": ".user_workspace_member",
    "Workspace": ".workspace",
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
    "ExportJobStatus",
    "ExportJobStatusStatus",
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
    "IntegrationEvent",
    "IntegrationEventStatus",
    "Invite",
    "InviteRole",
    "InviteStatus",
    "Submission",
    "SubmissionAttribution",
    "SubmissionMeta",
    "UnprocessableEntityErrorBody",
    "UserWorkspaceMember",
    "Workspace",
]
