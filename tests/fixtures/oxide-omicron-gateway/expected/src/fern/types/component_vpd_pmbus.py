

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ComponentVpdPmbus(UniversalBaseModel):
    """
    PMBus vital product data (VPD) read from a PMBus device.

    If the device does not support a particular VPD command, the field in this struct corresponding to that command will be `None`. Otherwise, the value contains the exact bytes returned by the device, including an empty value or any NUL bytes returned by the device.
    """

    ic_device_id: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    `IC_DEVICE_ID` (PMBus command 0xAD).
    """

    ic_device_rev: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    `IC_DEVICE_REV` (PMBus command 0xAE).
    """

    mfr_date: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    `MFR_DATE` (PMBus command 0x9D).
    """

    mfr_id: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    `MFR_ID` (PMBus command 0x99).
    """

    mfr_location: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    `MFR_LOCATION` (PMBus command 0x9C).
    """

    mfr_model: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    `MFR_MODEL` (PMBus command 0x9A).
    """

    mfr_revision: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    `MFR_REVISION` (PMBus command 0x9B).
    """

    mfr_serial: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    `MFR_SERIAL` (PMBus command 0x9E).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
