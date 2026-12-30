

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreSocialReferenceProto(UniversalBaseModel):
    """
    MapFacts GAIA ID assigned to this feature. These values are virtual GAIA IDs from MapFacts, and as such are not stored in Focus.
    """

    base_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="baseGaiaId"),
        pydantic.Field(
            alias="baseGaiaId",
            description="WARNING: Please do NOT introduce new uses; treat this field as if it were deprecated. ",
        ),
    ] = None
    """
    WARNING: Please do NOT introduce new uses; treat this field as if it were deprecated. 
    """

    claimed_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="claimedGaiaId"),
        pydantic.Field(
            alias="claimedGaiaId",
            description="GAIA ID used when a business has been claimed. This value is a robot GAIA ID. Robots are a special type of GAIA account used to denote identity for a user or a group of users, but are not logged-in directly by a user.",
        ),
    ] = None
    """
    GAIA ID used when a business has been claimed. This value is a robot GAIA ID. Robots are a special type of GAIA account used to denote identity for a user or a group of users, but are not logged-in directly by a user.
    """

    gaia_id_for_display: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gaiaIdForDisplay"),
        pydantic.Field(
            alias="gaiaIdForDisplay",
            description="WARNING: Please do NOT introduce new uses; treat this field as if it were deprecated. ",
        ),
    ] = None
    """
    WARNING: Please do NOT introduce new uses; treat this field as if it were deprecated. 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
