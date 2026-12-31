

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .delegation import Delegation
from .peer import Peer
from .principal import Principal
from .whoami_result_mode import WhoamiResultMode
from .whoami_result_status import WhoamiResultStatus


class WhoamiResult(UniversalBaseModel):
    """
    The principal, and the record it was built from, as the daemon saw them.
    """

    connection_id: str
    contract_generation: int
    delegation: typing.Optional[Delegation] = None
    group_lifetime_seconds: int
    mode: WhoamiResultMode
    peer: Peer
    principal: typing.Optional[Principal] = None
    refresh_due_at: typing.Optional[str] = None
    socket_path: str
    status: WhoamiResultStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
