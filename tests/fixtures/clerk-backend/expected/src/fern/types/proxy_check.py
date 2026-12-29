

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .proxy_check_object import ProxyCheckObject


class ProxyCheck(UniversalBaseModel):
    object: ProxyCheckObject
    id: str
    domain_id: str
    last_run_at: int
    proxy_url: str
    successful: bool
    created_at: int
    updated_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
