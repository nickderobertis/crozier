

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .hex_string import HexString


class TransactionRef(UniversalBaseModel):
    """
    On-chain transaction reference (hash + block)
    """

    hash: HexString
    block: typing.Optional[int] = pydantic.Field(default=None)
    """
    Block number, or null if not yet mined / unknown.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
