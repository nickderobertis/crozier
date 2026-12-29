

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanVolumeComputedAccessRights(UniversalBaseModel):
    """
    Volume related access rights that are computed by Goovols Syncher from partner and book metadata. This complements VolumeAccessRights. Next available ID: 4 (kblass)
    """

    can_family_share: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canFamilyShare"),
        pydantic.Field(alias="canFamilyShare", description="Whether this book can be shared with family members."),
    ] = None
    """
    Whether this book can be shared with family members.
    """

    panelization_feature_internal_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="panelizationFeatureInternalOnly"),
        pydantic.Field(
            alias="panelizationFeatureInternalOnly",
            description="Whether the panelization feature is enabled for internal users only.",
        ),
    ] = None
    """
    Whether the panelization feature is enabled for internal users only.
    """

    viewable_internal_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="viewableInternalOnly"),
        pydantic.Field(
            alias="viewableInternalOnly", description="Whether the book is viewable for internal users only."
        ),
    ] = None
    """
    Whether the book is viewable for internal users only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
