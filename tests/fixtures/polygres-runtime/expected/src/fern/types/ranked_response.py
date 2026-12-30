

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_warning import ContextWarning
from .ranked_collection import RankedCollection
from .ranked_response_mode import RankedResponseMode
from .ranked_response_results_item import RankedResponseResultsItem


class RankedResponse(UniversalBaseModel):
    collection: RankedCollection
    mode: RankedResponseMode
    request_id: str
    results: typing.List[RankedResponseResultsItem]
    warnings: typing.List[ContextWarning]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
