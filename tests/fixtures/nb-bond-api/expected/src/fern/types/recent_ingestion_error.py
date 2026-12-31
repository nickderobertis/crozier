

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RecentIngestionError(UniversalBaseModel):
    """
    Single entry in the ring buffer of recent ingestion errors
    """

    ts: float = pydantic.Field()
    """
    Unix-epoch ms when the error was observed
    """

    message: str = pydantic.Field()
    """
    Error message from the failing tick
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error code (ethers `err.code`) or class name; null when neither set
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
