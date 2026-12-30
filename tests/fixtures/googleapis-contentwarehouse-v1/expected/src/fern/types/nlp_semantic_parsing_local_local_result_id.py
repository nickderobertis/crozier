

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_point_proto import GeostorePointProto
from .geostore_rect_proto import GeostoreRectProto


class NlpSemanticParsingLocalLocalResultId(UniversalBaseModel):
    """
    This message holds all info the local assistant team will need to lookup a LocalResult in search.
    """

    feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto], FieldMetadata(alias="featureId"), pydantic.Field(alias="featureId")
    ] = None
    geocoding_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="geocodingAddress"),
        pydantic.Field(
            alias="geocodingAddress",
            description="The full address of the result. This should be a verbose address string that geocodes reliably.",
        ),
    ] = None
    """
    The full address of the result. This should be a verbose address string that geocodes reliably.
    """

    kg_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kgMid"),
        pydantic.Field(alias="kgMid", description="The knowledge graph reference of the result."),
    ] = None
    """
    The knowledge graph reference of the result.
    """

    position: typing.Optional[GeostorePointProto] = pydantic.Field(default=None)
    """
    The position of the result.
    """

    rect: typing.Optional[GeostoreRectProto] = pydantic.Field(default=None)
    """
    The position of the result, if it can't be expressed as a pointproto.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
