

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ResponseMetadata(UniversalBaseModel):
    """
    Extra metadata including "completion_window" ("24h" is the only supported value; requires background=true) and optional "stream_id" for grouping.
    """

    completion_window: typing.Optional[str] = None
    stream_id: typing.Optional[str] = None
    custom_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
