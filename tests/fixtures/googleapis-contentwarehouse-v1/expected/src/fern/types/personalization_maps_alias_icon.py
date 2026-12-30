

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_point_proto import GeostorePointProto
from .personalization_maps_alias_alias_id import PersonalizationMapsAliasAliasId
from .personalization_maps_alias_icon_feature_type import PersonalizationMapsAliasIconFeatureType
from .ptoken_p_token import PtokenPToken


class PersonalizationMapsAliasIcon(UniversalBaseModel):
    """
    A subset of an Alias that is stored on kansas max. It is used in Search for alias resolution and in Maps to show icons quickly on basetiles.
    """

    alias_id: typing_extensions.Annotated[
        typing.Optional[PersonalizationMapsAliasAliasId],
        FieldMetadata(alias="aliasId"),
        pydantic.Field(
            alias="aliasId",
            description="The id of the alias associated with this point. This is used to query for details for the info window and to display different icons depending on the AliasType contained in this message.",
        ),
    ] = None
    """
    The id of the alias associated with this point. This is used to query for details for the info window and to display different icons depending on the AliasType contained in this message.
    """

    dropped_pin_s2cell_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="droppedPinS2cellId"),
        pydantic.Field(
            alias="droppedPinS2cellId",
            description="If this is a dropped pin alias, the leaf (level 30) S2 cell ID corresponding to the aliased lat/lng. Calculated once and stored here so that it can safely be used as an identifier across clients without risk of rounding differences leading to different values.",
        ),
    ] = None
    """
    If this is a dropped pin alias, the leaf (level 30) S2 cell ID corresponding to the aliased lat/lng. Calculated once and stored here so that it can safely be used as an identifier across clients without risk of rounding differences leading to different values.
    """

    feature_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="featureId"),
        pydantic.Field(
            alias="featureId",
            description="The featureid that was associated with the alias when it was saved. If this is not set the lat/lng in 'point' is the aliased entity, i.e. this is a dropped pin alias.",
        ),
    ] = None
    """
    The featureid that was associated with the alias when it was saved. If this is not set the lat/lng in 'point' is the aliased entity, i.e. this is a dropped pin alias.
    """

    feature_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="featureName"),
        pydantic.Field(
            alias="featureName",
            description="For non-address feature aliases (e.g. businesses), the name of the feature (formatted from the FeatureProto) when it was saved.",
        ),
    ] = None
    """
    For non-address feature aliases (e.g. businesses), the name of the feature (formatted from the FeatureProto) when it was saved.
    """

    feature_type: typing_extensions.Annotated[
        typing.Optional[PersonalizationMapsAliasIconFeatureType],
        FieldMetadata(alias="featureType"),
        pydantic.Field(alias="featureType", description="The type of the feature associated with the alias."),
    ] = None
    """
    The type of the feature associated with the alias.
    """

    formatted_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedAddress"),
        pydantic.Field(
            alias="formattedAddress",
            description="One-line geocoded address that this lat/lng represents at the time this alias was created by the user.",
        ),
    ] = None
    """
    One-line geocoded address that this lat/lng represents at the time this alias was created by the user.
    """

    nickname: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-text alias if alias type is NICKNAME. Otherwise unset. Limited to 40 characters.
    """

    point: typing.Optional[GeostorePointProto] = pydantic.Field(default=None)
    """
    lat/lng the icon is to be shown at.
    """

    ptoken: typing.Optional[PtokenPToken] = pydantic.Field(default=None)
    """
    Encapsulates the privacy policy relevant signals for this event. See go/kansas-embedded-ptokens for additional details. Keep the type fully qualified in case (when) we decide to make proto compiler enforce '.ptoken.PToken' as the only allowed type for the field number 9099. Hence, don't remove the leading '.'. See go/protobuf-ptoken-field for details around the 9099 field number.
    """

    sticker_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="stickerId"),
        pydantic.Field(
            alias="stickerId",
            description="The id of the sticker asset chosen by the user to replace the default asset for the alias.",
        ),
    ] = None
    """
    The id of the sticker asset chosen by the user to replace the default asset for the alias.
    """

    synthetic_feature: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="syntheticFeature"),
        pydantic.Field(
            alias="syntheticFeature", description="If the feature associated with the alias has synthetic_geometry."
        ),
    ] = None
    """
    If the feature associated with the alias has synthetic_geometry.
    """

    timestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    [INTERNAL ONLY] Last update of bigtable by kansas, in microseconds. Volatile only and not saved in kansas column. inmemory only because >= 16.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
