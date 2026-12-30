

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .branch_info import BranchInfo
from .receiver_info import ReceiverInfo


class Pickup(ReceiverInfo):
    """
    Pickup of the order.
    """

    branch: typing.Optional[BranchInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
