

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .suggest_result import SuggestResult


class SuggestResponse(UniversalBaseModel):
    """
    Response of the suggest API.
    """

    suggest_results: typing_extensions.Annotated[
        typing.Optional[typing.List[SuggestResult]],
        FieldMetadata(alias="suggestResults"),
        pydantic.Field(alias="suggestResults", description="List of suggestions."),
    ] = None
    """
    List of suggestions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
