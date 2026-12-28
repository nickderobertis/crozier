

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .range_attribute_constraint_data import RangeAttributeConstraintData


class RangeAttributeConstraint(UniversalBaseModel):
    """
    Range attribute constraint to specify boundaries for integer value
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

    data: typing.Optional[RangeAttributeConstraintData] = pydantic.Field(default=None)
    """
    Integer Range Attribute Constraint Data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
