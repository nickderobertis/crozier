

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ServerErrorBody(UniversalBaseModel):
    message: typing.Optional[str] = None
    trace_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    You should send us this ID to investigate the issue.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
