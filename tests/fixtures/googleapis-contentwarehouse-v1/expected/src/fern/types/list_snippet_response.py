

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .list_snippet_response_row import ListSnippetResponseRow


class ListSnippetResponse(UniversalBaseModel):
    """
    Data to generate the list snippets UI.
    """

    header: typing.Optional[ListSnippetResponseRow] = None
    is_table: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTable"),
        pydantic.Field(alias="isTable", description="Should list be formatted as a table?"),
    ] = None
    """
    Should list be formatted as a table?
    """

    row: typing.Optional[typing.List[ListSnippetResponseRow]] = None
    total_rows: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="totalRows"),
        pydantic.Field(
            alias="totalRows", description="The number of rows annotated in the doc, of which 'row' is a subset."
        ),
    ] = None
    """
    The number of rows annotated in the doc, of which 'row' is a subset.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
