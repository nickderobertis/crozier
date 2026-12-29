

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .node_state import NodeState
from .provider_info_out import ProviderInfoOut


class NodeOut(UniversalBaseModel):
    """
    Data related to Node.
    """

    node_id: str
    state: NodeState
    network_ips: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    labels: typing.Optional[typing.Dict[str, typing.Any]] = None
    provider: typing.Optional[ProviderInfoOut] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
