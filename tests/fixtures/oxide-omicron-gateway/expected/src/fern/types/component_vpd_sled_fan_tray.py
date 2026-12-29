

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .barcode import Barcode
from .oxide_barcode import OxideBarcode


class ComponentVpdSledFanTray(UniversalBaseModel):
    fan0: Barcode
    fan1: Barcode
    fan2: Barcode
    identity: OxideBarcode
    vpd_board_identity: OxideBarcode

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
