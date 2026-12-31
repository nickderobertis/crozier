



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .error_detail_cause_info import ErrorDetailCauseInfo
    from .error_detail_cause_infos import ErrorDetailCauseInfos
    from .generic_error import GenericError
    from .scep_profiles import ScepProfiles
    from .scep_profiles_algorithm import ScepProfilesAlgorithm
    from .scep_profiles_algorithm_rsa import ScepProfilesAlgorithmRsa
    from .scep_profiles_certificate_attributes import ScepProfilesCertificateAttributes
    from .scep_profiles_certificate_attributes_dnsname import ScepProfilesCertificateAttributesDnsname
    from .scep_profiles_certificate_attributes_rfc822name import ScepProfilesCertificateAttributesRfc822Name
    from .scep_profiles_certificate_attributes_uniform_resource_identifier import (
        ScepProfilesCertificateAttributesUniformResourceIdentifier,
    )
    from .scep_profiles_scep_challenge import ScepProfilesScepChallenge
    from .scep_profiles_scep_challenge_dynamic import ScepProfilesScepChallengeDynamic
    from .scep_profiles_scep_challenge_dynamic_dynamic import ScepProfilesScepChallengeDynamicDynamic
    from .scep_profiles_scep_challenge_fixed import ScepProfilesScepChallengeFixed
    from .scep_profiles_scep_challenge_none import ScepProfilesScepChallengeNone
    from .scep_profiles_scep_challenge_none_none import ScepProfilesScepChallengeNoneNone
_dynamic_imports: typing.Dict[str, str] = {
    "ErrorDetailCauseInfo": ".error_detail_cause_info",
    "ErrorDetailCauseInfos": ".error_detail_cause_infos",
    "GenericError": ".generic_error",
    "ScepProfiles": ".scep_profiles",
    "ScepProfilesAlgorithm": ".scep_profiles_algorithm",
    "ScepProfilesAlgorithmRsa": ".scep_profiles_algorithm_rsa",
    "ScepProfilesCertificateAttributes": ".scep_profiles_certificate_attributes",
    "ScepProfilesCertificateAttributesDnsname": ".scep_profiles_certificate_attributes_dnsname",
    "ScepProfilesCertificateAttributesRfc822Name": ".scep_profiles_certificate_attributes_rfc822name",
    "ScepProfilesCertificateAttributesUniformResourceIdentifier": ".scep_profiles_certificate_attributes_uniform_resource_identifier",
    "ScepProfilesScepChallenge": ".scep_profiles_scep_challenge",
    "ScepProfilesScepChallengeDynamic": ".scep_profiles_scep_challenge_dynamic",
    "ScepProfilesScepChallengeDynamicDynamic": ".scep_profiles_scep_challenge_dynamic_dynamic",
    "ScepProfilesScepChallengeFixed": ".scep_profiles_scep_challenge_fixed",
    "ScepProfilesScepChallengeNone": ".scep_profiles_scep_challenge_none",
    "ScepProfilesScepChallengeNoneNone": ".scep_profiles_scep_challenge_none_none",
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
    "ErrorDetailCauseInfo",
    "ErrorDetailCauseInfos",
    "GenericError",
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
]
