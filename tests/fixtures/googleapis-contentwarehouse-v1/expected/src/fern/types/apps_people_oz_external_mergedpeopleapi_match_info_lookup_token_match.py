

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiMatchInfoLookupTokenMatch(UniversalBaseModel):
    """
    All the substring that were matched for the given query against the current field. Represents a substring of another string.
    """

    end_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="endIndex"),
        pydantic.Field(
            alias="endIndex",
            description="Index right after the last character that matches the query. length = end-start, we have substring = [start, end).",
        ),
    ] = None
    """
    Index right after the last character that matches the query. length = end-start, we have substring = [start, end).
    """

    start_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startIndex"),
        pydantic.Field(alias="startIndex", description="Index of the first unicode character that matches the query."),
    ] = None
    """
    Index of the first unicode character that matches the query.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
