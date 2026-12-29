

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .recall_check_response_status import RecallCheckResponseStatus


class RecallCheckResponse(UniversalBaseModel):
    candidate_count: int
    collection_id: str
    collection_name: str
    exact_count: int
    intersection_count: int
    minimum_recall: float
    recall: float
    request_id: str
    status: RecallCheckResponseStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
