

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class JsonSchemaAttributeConstraint(UniversalBaseModel):
    """
    JSON Schema attribute constraint restricting a string value to JSON conforming to an inline JSON Schema (draft 2020-12)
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

    data: str = pydantic.Field()
    """
    Inline JSON Schema document the value must conform to
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
