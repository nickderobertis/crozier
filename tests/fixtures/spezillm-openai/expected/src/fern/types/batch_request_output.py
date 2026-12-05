

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_request_output_error import BatchRequestOutputError
from .batch_request_output_response import BatchRequestOutputResponse


class BatchRequestOutput(UniversalBaseModel):
    """
    The per-line object of the batch output and error files
    """

    id: typing.Optional[str] = None
    custom_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A developer-provided per-request id that will be used to match outputs to inputs.
    """

    response: typing.Optional[BatchRequestOutputResponse] = None
    error: typing.Optional[BatchRequestOutputError] = pydantic.Field(default=None)
    """
    For requests that failed with a non-HTTP error, this will contain more information on the cause of the failure.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
