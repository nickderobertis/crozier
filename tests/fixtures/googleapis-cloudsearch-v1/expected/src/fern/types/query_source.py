

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .query_operator import QueryOperator
from .source import Source


class QuerySource(UniversalBaseModel):
    """
    List of sources that the user can search using the query API.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Display name of the data source."),
    ] = None
    """
    Display name of the data source.
    """

    operators: typing.Optional[typing.List[QueryOperator]] = pydantic.Field(default=None)
    """
    List of all operators applicable for this source.
    """

    short_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortName"),
        pydantic.Field(
            alias="shortName",
            description="A short name or alias for the source. This value can be used with the 'source' operator.",
        ),
    ] = None
    """
    A short name or alias for the source. This value can be used with the 'source' operator.
    """

    source: typing.Optional[Source] = pydantic.Field(default=None)
    """
    The name of the source
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
