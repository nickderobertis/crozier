

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_ontology_raw_g_concept_instance_proto import GeostoreOntologyRawGConceptInstanceProto


class GeostoreOntologyRawGConceptInstanceContainerProto(UniversalBaseModel):
    """
    The container for all GConceptInstances associated with a feature.
    """

    instance: typing.Optional[typing.List[GeostoreOntologyRawGConceptInstanceProto]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
