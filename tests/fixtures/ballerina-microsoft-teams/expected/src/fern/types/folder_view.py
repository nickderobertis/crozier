

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FolderView(UniversalBaseModel):
    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    sort_order: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sortOrder"),
        pydantic.Field(
            alias="sortOrder",
            description="If true, indicates that items should be sorted in descending order. Otherwise, items should be sorted ascending",
        ),
    ] = None
    """
    If true, indicates that items should be sorted in descending order. Otherwise, items should be sorted ascending
    """

    view_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="viewType"),
        pydantic.Field(alias="viewType", description="The type of view that should be used to represent the folder"),
    ] = None
    """
    The type of view that should be used to represent the folder
    """

    sort_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sortBy"),
        pydantic.Field(alias="sortBy", description="The method by which the folder should be sorted"),
    ] = None
    """
    The method by which the folder should be sorted
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
