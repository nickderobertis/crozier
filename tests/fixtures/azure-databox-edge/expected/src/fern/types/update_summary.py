

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .arm_base_model import ArmBaseModel
from .update_summary_properties import UpdateSummaryProperties


class UpdateSummary(ArmBaseModel):
    """
    Details about ongoing updates and availability of updates on the device.
    """

    properties: typing.Optional[UpdateSummaryProperties] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
