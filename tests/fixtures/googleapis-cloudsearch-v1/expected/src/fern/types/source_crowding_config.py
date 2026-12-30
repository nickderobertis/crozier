

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SourceCrowdingConfig(UniversalBaseModel):
    """
    Set search results crowding limits. Crowding is a situation in which multiple results from the same source or host "crowd out" other results, diminishing the quality of search for users. To foster better search quality and source diversity in search results, you can set a condition to reduce repetitive results by source.
    """

    num_results: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numResults"),
        pydantic.Field(
            alias="numResults",
            description="Maximum number of results allowed from a datasource in a result page as long as results from other sources are not exhausted. Value specified must not be negative. A default value is used if this value is equal to 0. To disable crowding, set the value greater than 100.",
        ),
    ] = None
    """
    Maximum number of results allowed from a datasource in a result page as long as results from other sources are not exhausted. Value specified must not be negative. A default value is used if this value is equal to 0. To disable crowding, set the value greater than 100.
    """

    num_suggestions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numSuggestions"),
        pydantic.Field(
            alias="numSuggestions",
            description="Maximum number of suggestions allowed from a source. No limits will be set on results if this value is less than or equal to 0.",
        ),
    ] = None
    """
    Maximum number of suggestions allowed from a source. No limits will be set on results if this value is less than or equal to 0.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
