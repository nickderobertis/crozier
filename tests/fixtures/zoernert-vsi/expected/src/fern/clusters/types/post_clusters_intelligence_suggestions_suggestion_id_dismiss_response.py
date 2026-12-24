

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_clusters_intelligence_suggestions_suggestion_id_dismiss_response_data import (
    PostClustersIntelligenceSuggestionsSuggestionIdDismissResponseData,
)


class PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    data: typing.Optional[PostClustersIntelligenceSuggestionsSuggestionIdDismissResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
