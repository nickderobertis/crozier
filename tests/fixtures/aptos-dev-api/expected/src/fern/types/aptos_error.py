

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AptosError(UniversalBaseModel):
    code: int
    message: str
    aptos_ledger_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The version of the latest transaction in the ledger.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
