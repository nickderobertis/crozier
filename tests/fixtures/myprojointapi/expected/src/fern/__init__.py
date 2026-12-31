



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        BadRequestErrorBody,
        Chat,
        ConflictErrorBody,
        Invitation,
        Message,
        NotFoundErrorBody,
        Notification,
        NotificationType,
        Project,
        Specialty,
        Task,
        TaskFull,
        TaskStatus,
        TaskTag,
        Team,
        TeamMemberRole,
        TeamMemberWithRole,
        TeamMemberWithTeam,
        User,
        UserGender,
    )
    from .errors import BadRequestError, ConflictError, ForbiddenError, NotFoundError, UnauthorizedError
    from . import chat, invitation, notification, project, social, system, task, team, upload, user
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .chat import EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .project import UndefinedC4B8B854D53Ceedc3B30B49C71Response
    from .system import ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse
    from .team import B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem, ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse
    from .upload import SixD7520B40260C0883693D3D1282Dab29Response
    from .user import (
        A3D0997507D30B809Dddae561603021CRequestGender,
        A3D0997507D30B809Dddae561603021CResponse,
        Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response,
        D8A40967986D4Ecaaa24C601E38F6C16Response,
        NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender,
        NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
        TwoDd578Ff7Aba2721293Dac66833B27D1Response,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "A3D0997507D30B809Dddae561603021CRequestGender": ".user",
    "A3D0997507D30B809Dddae561603021CResponse": ".user",
    "Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response": ".user",
    "AsyncFernApi": ".client",
    "B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem": ".team",
    "BadRequestError": ".errors",
    "BadRequestErrorBody": ".types",
    "Chat": ".types",
    "ConflictError": ".errors",
    "ConflictErrorBody": ".types",
    "D8A40967986D4Ecaaa24C601E38F6C16Response": ".user",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse": ".chat",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "Invitation": ".types",
    "Message": ".types",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender": ".user",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response": ".user",
    "NotFoundError": ".errors",
    "NotFoundErrorBody": ".types",
    "Notification": ".types",
    "NotificationType": ".types",
    "Project": ".types",
    "SixD7520B40260C0883693D3D1282Dab29Response": ".upload",
    "Specialty": ".types",
    "Task": ".types",
    "TaskFull": ".types",
    "TaskStatus": ".types",
    "TaskTag": ".types",
    "Team": ".types",
    "TeamMemberRole": ".types",
    "TeamMemberWithRole": ".types",
    "TeamMemberWithTeam": ".types",
    "ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse": ".system",
    "TwoDd578Ff7Aba2721293Dac66833B27D1Response": ".user",
    "UnauthorizedError": ".errors",
    "UndefinedC4B8B854D53Ceedc3B30B49C71Response": ".project",
    "User": ".types",
    "UserGender": ".types",
    "ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse": ".team",
    "__version__": ".version",
    "chat": ".chat",
    "invitation": ".invitation",
    "notification": ".notification",
    "project": ".project",
    "social": ".social",
    "system": ".system",
    "task": ".task",
    "team": ".team",
    "upload": ".upload",
    "user": ".user",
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
    "A3D0997507D30B809Dddae561603021CRequestGender",
    "A3D0997507D30B809Dddae561603021CResponse",
    "Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response",
    "AsyncFernApi",
    "B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem",
    "BadRequestError",
    "BadRequestErrorBody",
    "Chat",
    "ConflictError",
    "ConflictErrorBody",
    "D8A40967986D4Ecaaa24C601E38F6C16Response",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EightyF95Aa2668Fb1Ac5Ea02E4E625B68CfResponse",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "Invitation",
    "Message",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response",
    "NotFoundError",
    "NotFoundErrorBody",
    "Notification",
    "NotificationType",
    "Project",
    "SixD7520B40260C0883693D3D1282Dab29Response",
    "Specialty",
    "Task",
    "TaskFull",
    "TaskStatus",
    "TaskTag",
    "Team",
    "TeamMemberRole",
    "TeamMemberWithRole",
    "TeamMemberWithTeam",
    "ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse",
    "TwoDd578Ff7Aba2721293Dac66833B27D1Response",
    "UnauthorizedError",
    "UndefinedC4B8B854D53Ceedc3B30B49C71Response",
    "User",
    "UserGender",
    "ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse",
    "__version__",
    "chat",
    "invitation",
    "notification",
    "project",
    "social",
    "system",
    "task",
    "team",
    "upload",
    "user",
]
