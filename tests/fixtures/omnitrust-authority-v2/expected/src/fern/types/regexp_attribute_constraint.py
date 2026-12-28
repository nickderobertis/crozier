

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RegexpAttributeConstraint(UniversalBaseModel):
    """
    RegExp attribute constraint to restrict string value by regular expression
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

    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    Regular Expression Attribute Constraint Data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
