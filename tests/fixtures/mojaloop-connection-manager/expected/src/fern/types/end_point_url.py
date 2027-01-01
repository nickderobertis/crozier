

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_endpoint import BaseEndpoint
from .url_entry import UrlEntry


class EndPointUrl(BaseEndpoint):
    value: typing.Optional[UrlEntry] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
