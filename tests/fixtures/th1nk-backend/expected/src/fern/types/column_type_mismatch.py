

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ColumnTypeMismatch(UniversalBaseModel):
    """
    This is a type mismatch report for a specific column in a table structure.
    """

    column_index: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="columnIndex"), pydantic.Field(alias="columnIndex")
    ]
    replacement_search: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="replacementSearch"),
        pydantic.Field(
            alias="replacementSearch",
            description="If the mismatch can be resolved by replacing a value, this field contains the search string.",
        ),
    ] = None
    """
    If the mismatch can be resolved by replacing a value, this field contains the search string.
    """

    replacement_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="replacementValue"),
        pydantic.Field(
            alias="replacementValue",
            description="If the mismatch can be resolved by replacing a value, this field contains the replacement value.",
        ),
    ] = None
    """
    If the mismatch can be resolved by replacing a value, this field contains the replacement value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
