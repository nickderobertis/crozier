

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_navboost_craps_craps_device_os import QualityNavboostCrapsCrapsDeviceOs


class QualityNavboostCrapsCrapsDevice(UniversalBaseModel):
    """
    CrapsDevice has the gws interface, gws tier and operating system for events from QSessions.
    """

    os: typing.Optional[QualityNavboostCrapsCrapsDeviceOs] = None
    ux_interface: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="uxInterface"),
        pydantic.Field(
            alias="uxInterface",
            description="An enum taken from GWSLogEntryProto that indicates what type of device a request came from. This includes an entry for DESKTOP(1), MOBILE(2), and TABLET(3) devices. Reference: - gwslog(608): GWSLogEntryProto.ux_interface",
        ),
    ] = None
    """
    An enum taken from GWSLogEntryProto that indicates what type of device a request came from. This includes an entry for DESKTOP(1), MOBILE(2), and TABLET(3) devices. Reference: - gwslog(608): GWSLogEntryProto.ux_interface
    """

    ux_tier: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="uxTier"),
        pydantic.Field(
            alias="uxTier",
            description="Indicates the device browser tier for the given request. 1 means modern browsers, 3 means very old browsers, and 2 is everything in the middle. See Reference: - gwslog(609): GWSLogEntryProto.ux_tier",
        ),
    ] = None
    """
    Indicates the device browser tier for the given request. 1 means modern browsers, 3 means very old browsers, and 2 is everything in the middle. See Reference: - gwslog(609): GWSLogEntryProto.ux_tier
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
