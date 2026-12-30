

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ke_governance_typed_regions import KeGovernanceTypedRegions


class StorageGraphBfgLmsPolicyMetadata(UniversalBaseModel):
    """
    Metadata fields for LMS. See go/lms-online-restrictions for details.
    """

    client_ids_allowed: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="clientIdsAllowed"),
        pydantic.Field(alias="clientIdsAllowed"),
    ] = None
    is_editorial: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isEditorial"), pydantic.Field(alias="isEditorial")
    ] = None
    modifications_allowed: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="modificationsAllowed"),
        pydantic.Field(
            alias="modificationsAllowed",
            description="Int values corresponds to the values of image_repository.licensed.api.restrictions.Modification enum.",
        ),
    ] = None
    """
    Int values corresponds to the values of image_repository.licensed.api.restrictions.Modification enum.
    """

    regions_allowed: typing_extensions.Annotated[
        typing.Optional[KeGovernanceTypedRegions],
        FieldMetadata(alias="regionsAllowed"),
        pydantic.Field(alias="regionsAllowed"),
    ] = None
    regions_disallowed: typing_extensions.Annotated[
        typing.Optional[KeGovernanceTypedRegions],
        FieldMetadata(alias="regionsDisallowed"),
        pydantic.Field(alias="regionsDisallowed"),
    ] = None
    requires_attribution: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="requiresAttribution"), pydantic.Field(alias="requiresAttribution")
    ] = None
    requires_first_party_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="requiresFirstPartyOnly"),
        pydantic.Field(alias="requiresFirstPartyOnly"),
    ] = None
    requires_linkback: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="requiresLinkback"), pydantic.Field(alias="requiresLinkback")
    ] = None
    requires_share_alike: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="requiresShareAlike"), pydantic.Field(alias="requiresShareAlike")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
