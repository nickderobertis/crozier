

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseTimeouts(UniversalBaseModel):
    base_in_seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    Base timeout in seconds (max 30 minutes)
    """

    extra_time_per_page_in_seconds: typing.Optional[int] = pydantic.Field(default=None)
    """
    Additional timeout per page in seconds (max 5 minutes)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
