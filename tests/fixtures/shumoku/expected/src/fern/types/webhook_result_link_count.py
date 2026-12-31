

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WebhookResultLinkCount(UniversalBaseModel):
    success: bool
    topology_id: typing_extensions.Annotated[str, FieldMetadata(alias="topologyId"), pydantic.Field(alias="topologyId")]
    node_count: typing_extensions.Annotated[int, FieldMetadata(alias="nodeCount"), pydantic.Field(alias="nodeCount")]
    link_count: typing_extensions.Annotated[int, FieldMetadata(alias="linkCount"), pydantic.Field(alias="linkCount")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
