

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VertexBuildTableOutput(UniversalBaseModel):
    timestamp: typing.Optional[dt.datetime] = None
    id: str
    data: typing.Optional[typing.Dict[str, typing.Any]] = None
    artifacts: typing.Optional[typing.Dict[str, typing.Any]] = None
    params: typing.Optional[str] = None
    valid: bool
    flow_id: str
    build_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
