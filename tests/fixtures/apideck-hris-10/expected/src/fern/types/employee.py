

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address
from .bank_account import BankAccount
from .birthday import Birthday
from .company_id import CompanyId
from .company_name import CompanyName
from .country import Country
from .created_at import CreatedAt
from .created_by import CreatedBy
from .custom_field import CustomField
from .custom_mappings import CustomMappings
from .deceased_on import DeceasedOn
from .deleted import Deleted
from .deprecated_department import DeprecatedDepartment
from .description import Description
from .division import Division
from .email import Email
from .employee_compensation import EmployeeCompensation
from .employee_employment_role import EmployeeEmploymentRole
from .employee_job import EmployeeJob
from .employee_leaving_reason import EmployeeLeavingReason
from .employee_manager import EmployeeManager
from .employee_number import EmployeeNumber
from .employee_probation_period import EmployeeProbationPeriod
from .employment_status import EmploymentStatus
from .first_name import FirstName
from .gender import Gender
from .id import Id
from .initials import Initials
from .language import Language
from .last_name import LastName
from .middle_name import MiddleName
from .nationality import Nationality
from .person import Person
from .phone_number import PhoneNumber
from .photo_url import PhotoUrl
from .pronouns import Pronouns
from .record_url import RecordUrl
from .row_version import RowVersion
from .salutation import Salutation
from .social_link import SocialLink
from .social_security_number import SocialSecurityNumber
from .tags import Tags
from .team import Team
from .timezone import Timezone
from .title import Title
from .updated_at import UpdatedAt
from .updated_by import UpdatedBy


class Employee(UniversalBaseModel):
    addresses: typing.Optional[typing.List[Address]] = None
    bank_accounts: typing.Optional[typing.List[BankAccount]] = None
    birthday: typing.Optional[Birthday] = None
    company_id: typing.Optional[CompanyId] = None
    company_name: typing.Optional[CompanyName] = None
    compensations: typing.Optional[typing.List[EmployeeCompensation]] = None
    country_of_birth: typing.Optional[Country] = None
    created_at: typing.Optional[CreatedAt] = None
    created_by: typing.Optional[CreatedBy] = None
    custom_fields: typing.Optional[typing.List[CustomField]] = None
    custom_mappings: typing.Optional[CustomMappings] = None
    deceased_on: typing.Optional[DeceasedOn] = None
    deleted: typing.Optional[Deleted] = None
    department: typing.Optional[DeprecatedDepartment] = None
    department_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the department ID this employee belongs to.
    """

    department_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the department this employee belongs to.
    """

    description: typing.Optional[Description] = None
    dietary_preference: typing.Optional[str] = pydantic.Field(default=None)
    """
    Indicate the employee's dietary preference.
    """

    direct_reports: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Direct reports is an array of ids that reflect the individuals in an organizational hierarchy who are directly supervised by this specific employee.
    """

    display_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name used to display the employee, often a combination of their first and last names.
    """

    division: typing.Optional[Division] = None
    division_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the division this employee belongs to.
    """

    emails: typing.Optional[typing.List[Email]] = None
    employee_number: typing.Optional[EmployeeNumber] = None
    employment_end_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    An End Date is the date that the employee ended working at the company
    """

    employment_role: typing.Optional[EmployeeEmploymentRole] = None
    employment_start_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    A Start Date is the date that the employee started working at the company
    """

    employment_status: typing.Optional[EmploymentStatus] = None
    ethnicity: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ethnicity of the employee
    """

    first_name: typing.Optional[FirstName] = None
    food_allergies: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Indicate the employee's food allergies.
    """

    gender: typing.Optional[Gender] = None
    id: typing.Optional[Id] = None
    initials: typing.Optional[Initials] = None
    jobs: typing.Optional[typing.List[EmployeeJob]] = None
    languages: typing.Optional[typing.List[typing.Optional[Language]]] = None
    last_name: typing.Optional[LastName] = None
    leaving_reason: typing.Optional[EmployeeLeavingReason] = pydantic.Field(default=None)
    """
    The reason because the employment ended.
    """

    manager: typing.Optional[EmployeeManager] = None
    marital_status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The marital status of the employee.
    """

    middle_name: typing.Optional[MiddleName] = None
    nationalities: typing.Optional[typing.List[typing.Optional[Nationality]]] = None
    partner: typing.Optional[Person] = None
    phone_numbers: typing.Optional[typing.List[PhoneNumber]] = None
    photo_url: typing.Optional[PhotoUrl] = None
    preferred_language: typing.Optional[Language] = None
    preferred_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name the employee prefers to be addressed by, which may be different from their legal name.
    """

    probation_period: typing.Optional[EmployeeProbationPeriod] = None
    pronouns: typing.Optional[Pronouns] = None
    record_url: typing.Optional[RecordUrl] = None
    row_version: typing.Optional[RowVersion] = None
    salutation: typing.Optional[Salutation] = None
    social_links: typing.Optional[typing.List[SocialLink]] = None
    social_security_number: typing.Optional[SocialSecurityNumber] = None
    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    When the employee is imported as a new hire, this field indicates what system (e.g. the name of the ATS) this employee was imported from.
    """

    source_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the employee in the system this employee was imported from (e.g. the ID in the ATS).
    """

    tags: typing.Optional[Tags] = None
    tax_code: typing.Optional[str] = None
    tax_id: typing.Optional[str] = None
    team: typing.Optional[Team] = None
    timezone: typing.Optional[Timezone] = None
    title: typing.Optional[Title] = None
    updated_at: typing.Optional[UpdatedAt] = None
    updated_by: typing.Optional[UpdatedBy] = None
    works_remote: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates if the employee works from a remote location.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
