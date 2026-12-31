

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AttemptResponse(UniversalBaseModel):
    status: typing.Optional[float] = None
    latency: typing.Optional[int] = pydantic.Field(default=None)
    """
    Latancy of response in milliseconds
    """

    headers: typing.Optional[typing.Dict[str, typing.Any]] = None
    body: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
