

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Peer(UniversalBaseModel):
    """
    What the kernel recorded for the process that opened the connection.
    """

    captured_at: str
    gid: int
    pid: typing.Optional[int] = None
    uid: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
