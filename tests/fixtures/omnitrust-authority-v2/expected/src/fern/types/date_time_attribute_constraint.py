

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .date_time_attribute_constraint_data import DateTimeAttributeConstraintData


class DateTimeAttributeConstraint(UniversalBaseModel):
    """
    DateTime attribute constraint to specify boundaries for date value
    """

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

    data: typing.Optional[DateTimeAttributeConstraintData] = pydantic.Field(default=None)
    """
    DateTime Range Attribute Constraint Data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
