

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .employee_gender import EmployeeGender
from .employee_hiring import EmployeeHiring
from .employee_role import EmployeeRole


class Employee(UniversalBaseModel):
    id: typing.Optional[int] = None
    email: typing.Optional[str] = None
    login_email: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    full_name: typing.Optional[str] = None
    birthday_on: typing.Optional[str] = None
    role: typing.Optional[EmployeeRole] = None
    terminated_on: typing.Optional[str] = None
    gender: typing.Optional[EmployeeGender] = None
    nationality: typing.Optional[str] = None
    bank_number: typing.Optional[str] = None
    country: typing.Optional[str] = None
    city: typing.Optional[str] = None
    state: typing.Optional[str] = None
    postal_code: typing.Optional[str] = None
    address_line1: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="address_line_1"), pydantic.Field(alias="address_line_1")
    ] = None
    address_line2: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="address_line_2"), pydantic.Field(alias="address_line_2")
    ] = None
    identifier: typing.Optional[str] = None
    identifier_type: typing.Optional[str] = None
    company_id: typing.Optional[int] = None
    legal_entity_id: typing.Optional[int] = None
    manager_id: typing.Optional[int] = None
    timeoff_manager_id: typing.Optional[int] = None
    regular_access_starts_on: typing.Optional[str] = None
    phone_number: typing.Optional[str] = None
    social_security_number: typing.Optional[str] = None
    start_date: typing.Optional[str] = None
    location_id: typing.Optional[int] = None
    team_ids: typing.Optional[typing.List[int]] = None
    company_holiday_ids: typing.Optional[typing.List[int]] = None
    avatar: typing.Optional[str] = None
    company_identifier: typing.Optional[str] = None
    hiring: typing.Optional[EmployeeHiring] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
