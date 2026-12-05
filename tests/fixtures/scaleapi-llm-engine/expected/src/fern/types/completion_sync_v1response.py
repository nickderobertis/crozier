

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .completion_output import CompletionOutput


class CompletionSyncV1Response(UniversalBaseModel):
    """
    Response object for a synchronous prompt completion.
    """

    request_id: typing.Optional[str] = None
    output: typing.Optional[CompletionOutput] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
