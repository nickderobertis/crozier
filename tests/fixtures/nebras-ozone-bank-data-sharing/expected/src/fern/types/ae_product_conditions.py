

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeProductConditions(UniversalBaseModel):
    field: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Field"),
        pydantic.Field(alias="Field", description="Field in the product spec that the condition applies to"),
    ] = None
    """
    Field in the product spec that the condition applies to
    """

    operator: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Operator"),
        pydantic.Field(alias="Operator", description="Logical operator used in the condition (e.g., ==, >, <=, !=)"),
    ] = None
    """
    Logical operator used in the condition (e.g., ==, >, <=, !=)
    """

    value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Value"),
        pydantic.Field(alias="Value", description="Value used in the condition"),
    ] = None
    """
    Value used in the condition
    """

    description: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="Description"),
        pydantic.Field(alias="Description", description="Description of the fee, including purpose and applicability"),
    ]
    """
    Description of the fee, including purpose and applicability
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
