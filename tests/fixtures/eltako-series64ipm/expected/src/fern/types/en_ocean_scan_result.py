

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .en_ocean_scan_result_item import EnOceanScanResultItem


class EnOceanScanResult(UniversalBaseModel):
    """
    EnOcean scan result
    """

    items: typing.Optional[typing.List[EnOceanScanResultItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
