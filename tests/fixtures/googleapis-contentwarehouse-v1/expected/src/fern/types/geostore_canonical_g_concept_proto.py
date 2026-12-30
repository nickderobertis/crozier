

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_g_concept_instance_proto import GeostoreGConceptInstanceProto


class GeostoreCanonicalGConceptProto(UniversalBaseModel):
    """
    This proto represents a canonical gconcept of a business chain's members.
    """

    gconcept: typing.Optional[GeostoreGConceptInstanceProto] = None
    is_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRequired"),
        pydantic.Field(
            alias="isRequired",
            description="Whether the gconcept must be on a member. This must be true for a primary gconcept.",
        ),
    ] = None
    """
    Whether the gconcept must be on a member. This must be true for a primary gconcept.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
