

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_topologies_by_id_mapping_orphans_response_orphans_item import (
    GetTopologiesByIdMappingOrphansResponseOrphansItem,
)


class GetTopologiesByIdMappingOrphansResponse(UniversalBaseModel):
    orphans: typing.List[GetTopologiesByIdMappingOrphansResponseOrphansItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
