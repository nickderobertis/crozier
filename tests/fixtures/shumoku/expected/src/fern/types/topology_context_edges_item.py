

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_context_edges_item_from import TopologyContextEdgesItemFrom
from .topology_context_edges_item_to import TopologyContextEdgesItemTo


class TopologyContextEdgesItem(UniversalBaseModel):
    id: str
    from_: typing_extensions.Annotated[
        TopologyContextEdgesItemFrom, FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ]
    to: TopologyContextEdgesItemTo
    standard: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
