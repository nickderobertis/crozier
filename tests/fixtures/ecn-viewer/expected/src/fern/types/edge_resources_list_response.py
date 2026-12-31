

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .edge_resources_list_response_edge_resources_item import EdgeResourcesListResponseEdgeResourcesItem


class EdgeResourcesListResponse(UniversalBaseModel):
    edge_resources: typing_extensions.Annotated[
        typing.Optional[typing.List[EdgeResourcesListResponseEdgeResourcesItem]],
        FieldMetadata(alias="edgeResources"),
        pydantic.Field(alias="edgeResources"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
