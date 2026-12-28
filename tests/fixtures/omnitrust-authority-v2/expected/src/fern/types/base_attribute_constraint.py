

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .date_time_attribute_constraint_data import DateTimeAttributeConstraintData
from .range_attribute_constraint_data import RangeAttributeConstraintData


class Base(UniversalBaseModel):
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the constraint
    """

    error_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errorMessage"),
        pydantic.Field(alias="errorMessage", description="Error message to be displayed for wrong data"),
    ] = None
    """
    Error message to be displayed for wrong data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeConstraint_RegExp(Base):
    """
    Base Attribute Constraint definition
    """

    type: typing.Literal["regExp"] = "regExp"
    data: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeConstraint_Range(Base):
    """
    Base Attribute Constraint definition
    """

    type: typing.Literal["range"] = "range"
    data: typing.Optional[RangeAttributeConstraintData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeConstraint_DateTime(Base):
    """
    Base Attribute Constraint definition
    """

    type: typing.Literal["dateTime"] = "dateTime"
    data: typing.Optional[DateTimeAttributeConstraintData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeConstraint_JsonSchema(Base):
    """
    Base Attribute Constraint definition
    """

    type: typing.Literal["jsonSchema"] = "jsonSchema"
    data: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


BaseAttributeConstraint = typing_extensions.Annotated[
    typing.Union[
        BaseAttributeConstraint_RegExp,
        BaseAttributeConstraint_Range,
        BaseAttributeConstraint_DateTime,
        BaseAttributeConstraint_JsonSchema,
    ],
    pydantic.Field(discriminator="type"),
]
