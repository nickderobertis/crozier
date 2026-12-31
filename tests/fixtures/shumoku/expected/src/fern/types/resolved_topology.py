

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .network_graph import NetworkGraph


class ResolvedTopology(UniversalBaseModel):
    graph: NetworkGraph
    snapshot_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="snapshotCount"), pydantic.Field(alias="snapshotCount")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
