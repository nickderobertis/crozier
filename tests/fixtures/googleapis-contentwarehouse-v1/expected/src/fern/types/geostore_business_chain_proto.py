

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_canonical_g_concept_proto import GeostoreCanonicalGConceptProto


class GeostoreBusinessChainProto(UniversalBaseModel):
    """
    This holds data specific to business chain features.
    """

    canonical_gconcepts: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreCanonicalGConceptProto]],
        FieldMetadata(alias="canonicalGconcepts"),
        pydantic.Field(
            alias="canonicalGconcepts",
            description="Canonical GConcepts describe the ideal state of the GConcepts of this business chain's members.",
        ),
    ] = None
    """
    Canonical GConcepts describe the ideal state of the GConcepts of this business chain's members.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
