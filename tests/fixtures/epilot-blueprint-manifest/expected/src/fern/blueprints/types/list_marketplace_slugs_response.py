

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .list_marketplace_slugs_response_results_item import ListMarketplaceSlugsResponseResultsItem


class ListMarketplaceSlugsResponse(UniversalBaseModel):
    results: typing.Optional[typing.List[ListMarketplaceSlugsResponseResultsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
