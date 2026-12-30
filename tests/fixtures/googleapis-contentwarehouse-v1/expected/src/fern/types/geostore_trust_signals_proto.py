

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_source_trust_proto import GeostoreSourceTrustProto


class GeostoreTrustSignalsProto(UniversalBaseModel):
    source_trust: typing_extensions.Annotated[
        typing.Optional[GeostoreSourceTrustProto],
        FieldMetadata(alias="sourceTrust"),
        pydantic.Field(
            alias="sourceTrust",
            description="Trust signals for the source of a given observation, typically based on historical evidences or status (like internal Google operator).",
        ),
    ] = None
    """
    Trust signals for the source of a given observation, typically based on historical evidences or status (like internal Google operator).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
