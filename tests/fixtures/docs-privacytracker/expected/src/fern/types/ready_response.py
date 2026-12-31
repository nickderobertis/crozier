

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ready_response_status import ReadyResponseStatus


class ReadyResponse(UniversalBaseModel):
    status: ReadyResponseStatus
    checks: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Per-check detail from the deployment diagnostics — which probe
    failed and why. Shape is diagnostic output, not a stable contract.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
