

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tx_ref import TxRef


class AuctionTxs(UniversalBaseModel):
    """
    Lifecycle transaction references
    """

    create: TxRef
    close: typing.Optional[TxRef] = None
    finalise: typing.Optional[TxRef] = None
    cancel: typing.Optional[TxRef] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
