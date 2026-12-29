

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .barcode import Barcode
from .oxide_barcode import OxideBarcode


class ComponentVpd_OxideBarcode(UniversalBaseModel):
    type: typing.Literal["oxide_barcode"] = "oxide_barcode"
    part_number: str
    revision: int
    serial_number: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ComponentVpd_Mpn1Barcode(UniversalBaseModel):
    type: typing.Literal["mpn1_barcode"] = "mpn1_barcode"
    manufacturer: str
    part_number: str
    revision: str
    serial_number: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ComponentVpd_SledFanTray(UniversalBaseModel):
    type: typing.Literal["sled_fan_tray"] = "sled_fan_tray"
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


class ComponentVpd_Tmp11X(UniversalBaseModel):
    type: typing.Literal["tmp11x"] = "tmp11x"
    device_id: int
    eeprom1: int
    eeprom2: int
    eeprom3: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ComponentVpd_Pmbus(UniversalBaseModel):
    type: typing.Literal["pmbus"] = "pmbus"
    ic_device_id: typing.Optional[typing.List[int]] = None
    ic_device_rev: typing.Optional[typing.List[int]] = None
    mfr_date: typing.Optional[typing.List[int]] = None
    mfr_id: typing.Optional[typing.List[int]] = None
    mfr_location: typing.Optional[typing.List[int]] = None
    mfr_model: typing.Optional[typing.List[int]] = None
    mfr_revision: typing.Optional[typing.List[int]] = None
    mfr_serial: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ComponentVpd = typing_extensions.Annotated[
    typing.Union[
        ComponentVpd_OxideBarcode,
        ComponentVpd_Mpn1Barcode,
        ComponentVpd_SledFanTray,
        ComponentVpd_Tmp11X,
        ComponentVpd_Pmbus,
    ],
    pydantic.Field(discriminator="type"),
]
