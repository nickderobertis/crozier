

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_serviced_stop_proto import GeostoreServicedStopProto


class GeostoreTransitLineVariantProto(UniversalBaseModel):
    """
    A line variant is a specific instantiation of a line concept, denoted by the ordered set of stops and collection of segments that it traverses. Line variants are modeled as TYPE_ROUTE features with gcid:transit_line_variant. This proto stores line-variant-specific information that is not generally applicable to all routes. Schema Design Doc: go/transit-line-concepts-and-variants
    """

    line_concept: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="lineConcept"),
        pydantic.Field(alias="lineConcept", description="Reference to the line variant’s line concept."),
    ] = None
    """
    Reference to the line variant’s line concept.
    """

    stops: typing.Optional[typing.List[GeostoreServicedStopProto]] = pydantic.Field(default=None)
    """
    Ordered list of stations or platforms serviced by this line variant. The order is captured by the ServicedStopProto.index field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
