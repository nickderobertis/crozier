

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_g_concept_instance_proto import GeostoreGConceptInstanceProto
from .geostore_ontology_raw_g_concept_instance_proto_provider import GeostoreOntologyRawGConceptInstanceProtoProvider


class GeostoreOntologyRawGConceptInstanceProto(UniversalBaseModel):
    """
    A RawGConceptInstanceProto contains all data required by both internal and external clients. We store the 'public' data in a GConceptInstanceProto and the 'private' data inside of RawGConceptInstanceProto. NOTE: this doesn't really match the design we want anymore. Please talk to the Geo Schema team if you are planning to make use of the "private" fields below.
    """

    instance: typing.Optional[GeostoreGConceptInstanceProto] = pydantic.Field(default=None)
    """
    This is the 'public' section of the GConceptInstance.
    """

    is_added_by_edit: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAddedByEdit"),
        pydantic.Field(
            alias="isAddedByEdit",
            description="** DEPRECATED ** Was this GConcept explicitly added by an edit? Examples of gconcepts not added by edits include those inferred through geo ontology and those mapped from legacy category forms by the feature updater. Note that it is possible for both is_added_by_edit and is_inferred to be true - it means this gconcept is added by an edit and there is also another more fine-grained gconcept added by an edit.",
        ),
    ] = None
    """
    ** DEPRECATED ** Was this GConcept explicitly added by an edit? Examples of gconcepts not added by edits include those inferred through geo ontology and those mapped from legacy category forms by the feature updater. Note that it is possible for both is_added_by_edit and is_inferred to be true - it means this gconcept is added by an edit and there is also another more fine-grained gconcept added by an edit.
    """

    is_inferred: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isInferred"),
        pydantic.Field(alias="isInferred", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    provider: typing.Optional[GeostoreOntologyRawGConceptInstanceProtoProvider] = pydantic.Field(default=None)
    """
    ** DEPRECATED ** These two fields combined describe the source of a GConceptInstance. They are based on geostore/base/proto/datasourceprovider.proto. Their use has been deprecated. Use the FieldMetadataProto inside instance instead.
    """

    source_dataset: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceDataset"), pydantic.Field(alias="sourceDataset")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
