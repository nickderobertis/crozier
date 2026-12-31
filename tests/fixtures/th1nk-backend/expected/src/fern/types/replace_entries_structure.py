

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReplaceEntriesStructure(UniversalBaseModel):
    """
    This converter replaces entries in the table with the specified replacement value.
    Entries to replace can be selected by specifying either a search string or a regex search string.
    If both search and regexSearch are provided, the search will be used.
    The replacement value will be used to replace the entries.
    This converter only affects the specified area of the table.

    The converterType MUST be REPLACE_ENTRIES.
    """

    search: typing.Optional[str] = pydantic.Field(default=None)
    """
    The string to search for in the table.
    """

    regex_search: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="regexSearch"),
        pydantic.Field(alias="regexSearch", description="The regex pattern to search for in the table."),
    ] = None
    """
    The regex pattern to search for in the table.
    """

    replacement: str = pydantic.Field()
    """
    The value to replace the found entries with.
    """

    column_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="columnIndex"),
        pydantic.Field(alias="columnIndex", description="The indices of the columns to replace"),
    ] = None
    """
    The indices of the columns to replace
    """

    start_row: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startRow"),
        pydantic.Field(alias="startRow", description="The start row index of the area to search in (inclusive)."),
    ] = None
    """
    The start row index of the area to search in (inclusive).
    """

    end_row: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endRow"),
        pydantic.Field(alias="endRow", description="The end row index of the area to search in (exclusive)."),
    ] = None
    """
    The end row index of the area to search in (exclusive).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
