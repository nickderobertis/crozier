



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ErrorDetailCauseInfo,
        ErrorDetailCauseInfos,
        GenericError,
        ScepProfiles,
        ScepProfilesAlgorithm,
        ScepProfilesAlgorithmRsa,
        ScepProfilesCertificateAttributes,
        ScepProfilesCertificateAttributesDnsname,
        ScepProfilesCertificateAttributesRfc822Name,
        ScepProfilesCertificateAttributesUniformResourceIdentifier,
        ScepProfilesScepChallenge,
        ScepProfilesScepChallengeDynamic,
        ScepProfilesScepChallengeDynamicDynamic,
        ScepProfilesScepChallengeFixed,
        ScepProfilesScepChallengeNone,
        ScepProfilesScepChallengeNoneNone,
    )
    from .errors import BadRequestError, ConflictError, ForbiddenError, NotFoundError, UnauthorizedError
    from . import scep_profiles
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .scep_profiles import (
        GetSseConfigV1ScepProfilesRequestFolder,
        GetSseConfigV1ScepProfilesResponse,
        PostSseConfigV1ScepProfilesRequestType,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ConflictError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "ErrorDetailCauseInfo": ".types",
    "ErrorDetailCauseInfos": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GenericError": ".types",
    "GetSseConfigV1ScepProfilesRequestFolder": ".scep_profiles",
    "GetSseConfigV1ScepProfilesResponse": ".scep_profiles",
    "NotFoundError": ".errors",
    "PostSseConfigV1ScepProfilesRequestType": ".scep_profiles",
    "ScepProfiles": ".types",
    "ScepProfilesAlgorithm": ".types",
    "ScepProfilesAlgorithmRsa": ".types",
    "ScepProfilesCertificateAttributes": ".types",
    "ScepProfilesCertificateAttributesDnsname": ".types",
    "ScepProfilesCertificateAttributesRfc822Name": ".types",
    "ScepProfilesCertificateAttributesUniformResourceIdentifier": ".types",
    "ScepProfilesScepChallenge": ".types",
    "ScepProfilesScepChallengeDynamic": ".types",
    "ScepProfilesScepChallengeDynamicDynamic": ".types",
    "ScepProfilesScepChallengeFixed": ".types",
    "ScepProfilesScepChallengeNone": ".types",
    "ScepProfilesScepChallengeNoneNone": ".types",
    "UnauthorizedError": ".errors",
    "__version__": ".version",
    "scep_profiles": ".scep_profiles",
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
    "BadRequestError",
    "ConflictError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "ErrorDetailCauseInfo",
    "ErrorDetailCauseInfos",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GenericError",
    "GetSseConfigV1ScepProfilesRequestFolder",
    "GetSseConfigV1ScepProfilesResponse",
    "NotFoundError",
    "PostSseConfigV1ScepProfilesRequestType",
    "ScepProfiles",
    "ScepProfilesAlgorithm",
    "ScepProfilesAlgorithmRsa",
    "ScepProfilesCertificateAttributes",
    "ScepProfilesCertificateAttributesDnsname",
    "ScepProfilesCertificateAttributesRfc822Name",
    "ScepProfilesCertificateAttributesUniformResourceIdentifier",
    "ScepProfilesScepChallenge",
    "ScepProfilesScepChallengeDynamic",
    "ScepProfilesScepChallengeDynamicDynamic",
    "ScepProfilesScepChallengeFixed",
    "ScepProfilesScepChallengeNone",
    "ScepProfilesScepChallengeNoneNone",
    "UnauthorizedError",
    "__version__",
    "scep_profiles",
]
