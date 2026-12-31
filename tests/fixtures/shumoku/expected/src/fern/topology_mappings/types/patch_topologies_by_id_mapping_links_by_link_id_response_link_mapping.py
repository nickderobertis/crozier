

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PatchTopologiesByIdMappingLinksByLinkIdResponseLinkMapping(UniversalBaseModel):
    monitored_node_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="monitoredNodeId"), pydantic.Field(alias="monitoredNodeId")
    ] = None
    interface: typing.Optional[str] = None
    bandwidth: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
