

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .geostore_g_concept_instance_proto_prominence import GeostoreGConceptInstanceProtoProminence


class GeostoreGConceptInstanceProto(UniversalBaseModel):
    """
    A GConceptInstanceProto contains a GConceptID (which is the unique identifier of a GConcept, a category in the Geo Ontology).
    """

    gconcept_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gconceptId"),
        pydantic.Field(alias="gconceptId", description='The unique identifier of a GConcept (e.g. "gcid:railway").'),
    ] = None
    """
    The unique identifier of a GConcept (e.g. "gcid:railway").
    """

    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for this GConcept.
    """

    prominence: typing.Optional[GeostoreGConceptInstanceProtoProminence] = pydantic.Field(default=None)
    """
    The relative prominence of this category to this feature according to the data provider, as one of the values from the enum above. Prominence is a measure of how well the given GConcept describes the feature. An example is a gas station with convenience store and ATM. All three GConcepts are very relevant, but the gas_station GConcept is the most prominent. If the prominence of this GConcept is unknown, this field should not be set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
