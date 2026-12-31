

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LedgerInfo(UniversalBaseModel):
    chain_id: int = pydantic.Field()
    """
    The blockchain chain id.
    """

    ledger_version: str = pydantic.Field()
    """
    The version of the latest transaction in the ledger.
    """

    ledger_timestamp: str = pydantic.Field()
    """
    Timestamp in microseconds, e.g. ledger / block creation timestamp.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
