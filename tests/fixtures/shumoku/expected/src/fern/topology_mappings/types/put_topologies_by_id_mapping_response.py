

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.topology import Topology
from .put_topologies_by_id_mapping_response_skipped import PutTopologiesByIdMappingResponseSkipped


class PutTopologiesByIdMappingResponse(Topology):
    skipped: PutTopologiesByIdMappingResponseSkipped

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
