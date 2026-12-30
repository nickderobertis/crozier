



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .address_dto import AddressDto
    from .address_dto_address_categories_item import AddressDtoAddressCategoriesItem
    from .attachment_dto import AttachmentDto
    from .bad_request_error_body import BadRequestErrorBody
    from .bygg_r_case_dto import ByggRCaseDto
    from .bygg_r_case_dto_stakeholders_item import ByggRCaseDtoStakeholdersItem
    from .case_dto import CaseDto
    from .case_dto_stakeholders_item import CaseDtoStakeholdersItem
    from .case_mapping import CaseMapping
    from .case_mapping_system import CaseMappingSystem
    from .case_resource_response_dto import CaseResourceResponseDto
    from .case_status_dto import CaseStatusDto
    from .case_status_dto_system import CaseStatusDtoSystem
    from .constraint_violation_problem import ConstraintViolationProblem
    from .coordinates_dto import CoordinatesDto
    from .ecos_case_dto import EcosCaseDto
    from .ecos_case_dto_stakeholders_item import EcosCaseDtoStakeholdersItem
    from .facility_dto import FacilityDto
    from .future_case_dto import FutureCaseDto
    from .future_case_dto_stakeholders_item import FutureCaseDtoStakeholdersItem
    from .organization_dto import OrganizationDto
    from .other_case_dto import OtherCaseDto
    from .other_case_dto_stakeholders_item import OtherCaseDtoStakeholdersItem
    from .person_dto import PersonDto
    from .problem import Problem
    from .stakeholder_dto import StakeholderDto
    from .stakeholder_dto_type import StakeholderDtoType
    from .throwable_problem import ThrowableProblem
    from .violation import Violation
_dynamic_imports: typing.Dict[str, str] = {
    "AddressDto": ".address_dto",
    "AddressDtoAddressCategoriesItem": ".address_dto_address_categories_item",
    "AttachmentDto": ".attachment_dto",
    "BadRequestErrorBody": ".bad_request_error_body",
    "ByggRCaseDto": ".bygg_r_case_dto",
    "ByggRCaseDtoStakeholdersItem": ".bygg_r_case_dto_stakeholders_item",
    "CaseDto": ".case_dto",
    "CaseDtoStakeholdersItem": ".case_dto_stakeholders_item",
    "CaseMapping": ".case_mapping",
    "CaseMappingSystem": ".case_mapping_system",
    "CaseResourceResponseDto": ".case_resource_response_dto",
    "CaseStatusDto": ".case_status_dto",
    "CaseStatusDtoSystem": ".case_status_dto_system",
    "ConstraintViolationProblem": ".constraint_violation_problem",
    "CoordinatesDto": ".coordinates_dto",
    "EcosCaseDto": ".ecos_case_dto",
    "EcosCaseDtoStakeholdersItem": ".ecos_case_dto_stakeholders_item",
    "FacilityDto": ".facility_dto",
    "FutureCaseDto": ".future_case_dto",
    "FutureCaseDtoStakeholdersItem": ".future_case_dto_stakeholders_item",
    "OrganizationDto": ".organization_dto",
    "OtherCaseDto": ".other_case_dto",
    "OtherCaseDtoStakeholdersItem": ".other_case_dto_stakeholders_item",
    "PersonDto": ".person_dto",
    "Problem": ".problem",
    "StakeholderDto": ".stakeholder_dto",
    "StakeholderDtoType": ".stakeholder_dto_type",
    "ThrowableProblem": ".throwable_problem",
    "Violation": ".violation",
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
    "AttachmentDto",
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
    "EcosCaseDto",
    "EcosCaseDtoStakeholdersItem",
    "FacilityDto",
    "FutureCaseDto",
    "FutureCaseDtoStakeholdersItem",
    "OrganizationDto",
    "OtherCaseDto",
    "OtherCaseDtoStakeholdersItem",
    "PersonDto",
    "Problem",
    "StakeholderDto",
    "StakeholderDtoType",
    "ThrowableProblem",
    "Violation",
]
