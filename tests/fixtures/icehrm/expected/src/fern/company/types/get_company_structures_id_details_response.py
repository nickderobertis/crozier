

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetCompanyStructuresIdDetailsResponse(UniversalBaseModel):
    id: typing.Optional[int] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    type: typing.Optional[str] = None
    country: typing.Optional[str] = None
    timezone: typing.Optional[str] = None
    parent: typing.Optional[int] = None
    heads: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    children: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    employees: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    employee_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="employeeCount"), pydantic.Field(alias="employeeCount")
    ] = None
    child_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="childCount"), pydantic.Field(alias="childCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
