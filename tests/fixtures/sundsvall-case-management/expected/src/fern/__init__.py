



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AddressDto,
        AddressDtoAddressCategoriesItem,
        AttachmentDto,
        BadRequestErrorBody,
        ByggRCaseDto,
        ByggRCaseDtoStakeholdersItem,
        CaseDto,
        CaseDtoStakeholdersItem,
        CaseMapping,
        CaseMappingSystem,
        CaseResourceResponseDto,
        CaseStatusDto,
        CaseStatusDtoSystem,
        ConstraintViolationProblem,
        CoordinatesDto,
        EcosCaseDto,
        EcosCaseDtoStakeholdersItem,
        FacilityDto,
        FutureCaseDto,
        FutureCaseDtoStakeholdersItem,
        OrganizationDto,
        OtherCaseDto,
        OtherCaseDtoStakeholdersItem,
        PersonDto,
        Problem,
        StakeholderDto,
        StakeholderDtoType,
        ThrowableProblem,
        Violation,
    )
    from .errors import BadGatewayError, BadRequestError, InternalServerError, NotFoundError
    from . import api, attachments, case_mappings, cases, status
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AddressDto": ".types",
    "AddressDtoAddressCategoriesItem": ".types",
    "AsyncFernApi": ".client",
    "AttachmentDto": ".types",
    "BadGatewayError": ".errors",
    "BadRequestError": ".errors",
    "BadRequestErrorBody": ".types",
    "ByggRCaseDto": ".types",
    "ByggRCaseDtoStakeholdersItem": ".types",
    "CaseDto": ".types",
    "CaseDtoStakeholdersItem": ".types",
    "CaseMapping": ".types",
    "CaseMappingSystem": ".types",
    "CaseResourceResponseDto": ".types",
    "CaseStatusDto": ".types",
    "CaseStatusDtoSystem": ".types",
    "ConstraintViolationProblem": ".types",
    "CoordinatesDto": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EcosCaseDto": ".types",
    "EcosCaseDtoStakeholdersItem": ".types",
    "FacilityDto": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "FutureCaseDto": ".types",
    "FutureCaseDtoStakeholdersItem": ".types",
    "InternalServerError": ".errors",
    "NotFoundError": ".errors",
    "OrganizationDto": ".types",
    "OtherCaseDto": ".types",
    "OtherCaseDtoStakeholdersItem": ".types",
    "PersonDto": ".types",
    "Problem": ".types",
    "StakeholderDto": ".types",
    "StakeholderDtoType": ".types",
    "ThrowableProblem": ".types",
    "Violation": ".types",
    "__version__": ".version",
    "api": ".api",
    "attachments": ".attachments",
    "case_mappings": ".case_mappings",
    "cases": ".cases",
    "status": ".status",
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
    "AddressDto",
    "AddressDtoAddressCategoriesItem",
    "AsyncFernApi",
    "AttachmentDto",
    "BadGatewayError",
    "BadRequestError",
    "BadRequestErrorBody",
    "ByggRCaseDto",
    "ByggRCaseDtoStakeholdersItem",
    "CaseDto",
    "CaseDtoStakeholdersItem",
    "CaseMapping",
    "CaseMappingSystem",
    "CaseResourceResponseDto",
    "CaseStatusDto",
    "CaseStatusDtoSystem",
    "ConstraintViolationProblem",
    "CoordinatesDto",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EcosCaseDto",
    "EcosCaseDtoStakeholdersItem",
    "FacilityDto",
    "FernApi",
    "FernApiEnvironment",
    "FutureCaseDto",
    "FutureCaseDtoStakeholdersItem",
    "InternalServerError",
    "NotFoundError",
    "OrganizationDto",
    "OtherCaseDto",
    "OtherCaseDtoStakeholdersItem",
    "PersonDto",
    "Problem",
    "StakeholderDto",
    "StakeholderDtoType",
    "ThrowableProblem",
    "Violation",
    "__version__",
    "api",
    "attachments",
    "case_mappings",
    "cases",
    "status",
]
