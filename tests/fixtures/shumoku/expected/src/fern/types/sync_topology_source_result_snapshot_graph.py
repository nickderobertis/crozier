

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SyncTopologySourceResultSnapshotGraph(UniversalBaseModel):
    version: typing.Optional[str] = None
    name: typing.Optional[str] = None
    nodes: typing.List[typing.Dict[str, typing.Any]]
    links: typing.List[typing.Dict[str, typing.Any]]
    subgraphs: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    settings: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
