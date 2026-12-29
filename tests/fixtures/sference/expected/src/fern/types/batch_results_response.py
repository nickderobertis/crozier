

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_results_response_status import BatchResultsResponseStatus


class BatchResultsResponse(UniversalBaseModel):
    batch_id: str
    status: BatchResultsResponseStatus
    output_url: typing.Optional[str] = None
    completed_at: typing.Optional[str] = None
    results: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = pydantic.Field(default=None)
    """
    Per-request outcomes when batch is completed or failed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
