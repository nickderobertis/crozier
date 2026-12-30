

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sort_options_sort_order import SortOptionsSortOrder


class SortOptions(UniversalBaseModel):
    operator_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="operatorName"),
        pydantic.Field(
            alias="operatorName",
            description="The name of the operator corresponding to the field to sort on. The corresponding property must be marked as sortable.",
        ),
    ] = None
    """
    The name of the operator corresponding to the field to sort on. The corresponding property must be marked as sortable.
    """

    sort_order: typing_extensions.Annotated[
        typing.Optional[SortOptionsSortOrder],
        FieldMetadata(alias="sortOrder"),
        pydantic.Field(alias="sortOrder", description="Ascending is the default sort order"),
    ] = None
    """
    Ascending is the default sort order
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
