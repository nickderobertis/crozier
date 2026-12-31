

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.topology import Topology
from .patch_topologies_by_id_mapping_links_by_link_id_response_link_mapping import (
    PatchTopologiesByIdMappingLinksByLinkIdResponseLinkMapping,
)


class PatchTopologiesByIdMappingLinksByLinkIdResponse(UniversalBaseModel):
    success: bool
    topology: Topology
    link_mapping: typing_extensions.Annotated[
        typing.Optional[PatchTopologiesByIdMappingLinksByLinkIdResponseLinkMapping],
        FieldMetadata(alias="linkMapping"),
        pydantic.Field(alias="linkMapping"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
