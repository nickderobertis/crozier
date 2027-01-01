

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.enum_data_type import EnumDataType


class OrganizationFormDtoCreationAdditionalFieldsItem_String(UniversalBaseModel):
    type: typing.Literal["string"] = "string"
    id: str
    mandatory: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class OrganizationFormDtoCreationAdditionalFieldsItem_Enum(UniversalBaseModel):
    type: typing.Literal["enum"] = "enum"
    id: str
    mandatory: bool
    data: EnumDataType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class OrganizationFormDtoCreationAdditionalFieldsItem_Json(UniversalBaseModel):
    type: typing.Literal["json"] = "json"
    id: str
    mandatory: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


OrganizationFormDtoCreationAdditionalFieldsItem = typing_extensions.Annotated[
    typing.Union[
        OrganizationFormDtoCreationAdditionalFieldsItem_String,
        OrganizationFormDtoCreationAdditionalFieldsItem_Enum,
        OrganizationFormDtoCreationAdditionalFieldsItem_Json,
    ],
    pydantic.Field(discriminator="type"),
]
