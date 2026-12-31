

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_request import ConfigRequest
from .custom import Custom
from .label import Label
from .location_request import LocationRequest
from .metadata import Metadata


class ItemUpdate(UniversalBaseModel):
    config_request: typing.Optional[ConfigRequest] = None
    custom: typing.Optional[Custom] = None
    label: typing.Optional[Label] = None
    location_request: typing.Optional[LocationRequest] = None
    metadata: typing.Optional[Metadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
