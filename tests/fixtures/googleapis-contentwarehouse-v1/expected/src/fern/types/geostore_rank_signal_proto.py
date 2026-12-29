

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .geostore_rank_signal_proto_type import GeostoreRankSignalProtoType


class GeostoreRankSignalProto(UniversalBaseModel):
    """
    This message is embedded in the RankDetailsProto (below). It represents one rank signal, which is a floating point value estimating the Oyster Rank of the feature.
    """

    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for this signal.
    """

    rank: typing.Optional[float] = pydantic.Field(default=None)
    """
    A value in the range [0, 1] estimating Oyster Rank according to this signal. Non-provider specific signals (e.g. SIGNAL_POPULATION) are interpreted by some common code in the ranking pipeline. Because of that, data providers should leave this field empty when setting such signals (so that the rank assignment can be uniform across all features regardless of contributing data providers). On the other hand, provider-specific signals (e.g. SIGNAL_ZENRIN_CITY_CATEGORY) are required to specify the rank field (it is not optional for them). That is because no code other than that of the provider itself will be able to fill in a meaningful value later on. We don't want clients to be reading from the raw_scalar / raw_string fields to interpret the data.
    """

    raw_scalar: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rawScalar"),
        pydantic.Field(
            alias="rawScalar",
            description="The raw scalar value that was used to compute 'rank' above. The meaning of this attribute changes depending on the signal type.",
        ),
    ] = None
    """
    The raw scalar value that was used to compute 'rank' above. The meaning of this attribute changes depending on the signal type.
    """

    raw_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawString"),
        pydantic.Field(
            alias="rawString",
            description="The raw string value that was used to compute 'rank' above. The meaning of this attribute changes depending on the signal type.",
        ),
    ] = None
    """
    The raw string value that was used to compute 'rank' above. The meaning of this attribute changes depending on the signal type.
    """

    type: typing.Optional[GeostoreRankSignalProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
