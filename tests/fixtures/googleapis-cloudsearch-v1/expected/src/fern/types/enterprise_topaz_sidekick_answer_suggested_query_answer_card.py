

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_answer_suggested_query_category import (
    EnterpriseTopazSidekickAnswerSuggestedQueryCategory,
)


class EnterpriseTopazSidekickAnswerSuggestedQueryAnswerCard(UniversalBaseModel):
    """
    Contains a list of suggested queries. Allows the user to determine what natural language queries they can ask Cloud Search (e.g. "what can I search for?").
    """

    suggested_query_category: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickAnswerSuggestedQueryCategory]],
        FieldMetadata(alias="suggestedQueryCategory"),
        pydantic.Field(alias="suggestedQueryCategory", description="A list of queries to suggest."),
    ] = None
    """
    A list of queries to suggest.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
