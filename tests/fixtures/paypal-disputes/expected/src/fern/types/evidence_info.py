

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .refund_ids_list import RefundIdsList
from .tracking_info_list import TrackingInfoList


class EvidenceInfo(UniversalBaseModel):
    """
    The evidence-related information.
    """

    tracking_info: typing.Optional[TrackingInfoList] = None
    refund_ids: typing.Optional[RefundIdsList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
