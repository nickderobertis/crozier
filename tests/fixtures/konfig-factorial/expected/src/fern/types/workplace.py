

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Workplace(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    country: typing.Optional[str] = None
    state: typing.Optional[str] = None
    city: typing.Optional[str] = None
    address_line1: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="address_line_1"), pydantic.Field(alias="address_line_1")
    ] = None
    address_line2: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="address_line_2"), pydantic.Field(alias="address_line_2")
    ] = None
    postal_code: typing.Optional[str] = None
    phone_number: typing.Optional[str] = None
    company_id: typing.Optional[int] = None
    payroll_policy_id: typing.Optional[int] = None
    main: typing.Optional[bool] = None
    timezone: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
