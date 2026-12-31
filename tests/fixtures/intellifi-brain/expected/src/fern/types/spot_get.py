

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .id_read_only import IdReadOnly
from .location import Location
from .spot_base import SpotBase
from .url import Url


class SpotGet(SpotBase):
    report_location: typing.Optional[Location] = None
    report_location_id: typing.Optional[IdReadOnly] = None
    report_location_url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
