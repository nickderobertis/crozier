

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .arm_base_model import ArmBaseModel
from .data_box_edge_device_extended_info_properties import DataBoxEdgeDeviceExtendedInfoProperties


class DataBoxEdgeDeviceExtendedInfo(ArmBaseModel):
    """
    The extended Info of the Data Box Edge/Gateway device.
    """

    properties: typing.Optional[DataBoxEdgeDeviceExtendedInfoProperties] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
