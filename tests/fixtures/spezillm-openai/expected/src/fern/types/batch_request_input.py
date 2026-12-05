

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_request_input_method import BatchRequestInputMethod


class BatchRequestInput(UniversalBaseModel):
    """
    The per-line object of the batch input file
    """

    custom_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A developer-provided per-request id that will be used to match outputs to inputs. Must be unique for each request in a batch.
    """

    method: typing.Optional[BatchRequestInputMethod] = pydantic.Field(default=None)
    """
    The HTTP method to be used for the request. Currently only `POST` is supported.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The OpenAI API relative URL to be used for the request. Currently `/v1/chat/completions`, `/v1/embeddings`, and `/v1/completions` are supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
