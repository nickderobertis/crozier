

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_account_email import AppsPeopleOzExternalMergedpeopleapiAccountEmail
from .apps_people_oz_external_mergedpeopleapi_customer_info import AppsPeopleOzExternalMergedpeopleapiCustomerInfo
from .apps_people_oz_external_mergedpeopleapi_email import AppsPeopleOzExternalMergedpeopleapiEmail
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .apps_people_oz_external_mergedpeopleapi_profile_owner_stats import (
    AppsPeopleOzExternalMergedpeopleapiProfileOwnerStats,
)
from .apps_people_oz_external_mergedpeopleapi_read_only_profile_info_block_type_item import (
    AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoBlockTypeItem,
)
from .apps_people_oz_external_mergedpeopleapi_read_only_profile_info_domain_info import (
    AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoDomainInfo,
)
from .apps_people_oz_external_mergedpeopleapi_read_only_profile_info_incoming_block_type_item import (
    AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoIncomingBlockTypeItem,
)
from .apps_people_oz_external_mergedpeopleapi_read_only_profile_info_object_type import (
    AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoObjectType,
)
from .apps_people_oz_external_mergedpeopleapi_read_only_profile_info_owner_user_type_item import (
    AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem,
)
from .apps_people_oz_external_mergedpeopleapi_read_only_profile_info_plus_page_type import (
    AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoPlusPageType,
)


class AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfo(UniversalBaseModel):
    """
    Metadata information about a profile. This message replaces legacy profile-specific singleton fields from the PersonMetadata proto (singleton top level Person fields are not compatible with non-profile-centric person results, which may include multiple profile containers).
    """

    account_email: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAccountEmail],
        FieldMetadata(alias="accountEmail"),
        pydantic.Field(
            alias="accountEmail",
            description="The account email linked to the profile, if any exists and is visible to the requester.",
        ),
    ] = None
    """
    The account email linked to the profile, if any exists and is visible to the requester.
    """

    block_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoBlockTypeItem]],
        FieldMetadata(alias="blockType"),
        pydantic.Field(alias="blockType", description="Indicates whether the profile owner has blocked this person."),
    ] = None
    """
    Indicates whether the profile owner has blocked this person.
    """

    customer_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiCustomerInfo],
        FieldMetadata(alias="customerInfo"),
        pydantic.Field(
            alias="customerInfo",
            description="CustomerInfo for dasher user. The reader has to explicitly request this in the field_mask as 'read_only_profile_info.customer_info'",
        ),
    ] = None
    """
    CustomerInfo for dasher user. The reader has to explicitly request this in the field_mask as 'read_only_profile_info.customer_info'
    """

    domain_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoDomainInfo],
        FieldMetadata(alias="domainInfo"),
        pydantic.Field(
            alias="domainInfo",
            description="DEPRECATED. Use the `ReadOnlyProfileInfo.customer_info` field instead (b/138120418). Only populated if in_viewer_domain is true.",
        ),
    ] = None
    """
    DEPRECATED. Use the `ReadOnlyProfileInfo.customer_info` field instead (b/138120418). Only populated if in_viewer_domain is true.
    """

    in_viewer_domain: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inViewerDomain"),
        pydantic.Field(
            alias="inViewerDomain",
            description="DEPRECATED. Proxying trust between users in a domain should use go/flex-orgs-platform. For more info see: http://doc/18i0-C7vWcz2UuXYBsmulnriVCK3_EuMPpRlPa2OmMHw#heading=h.dobotdwx25kg Indicates whether the profile owner is in the same domain as the viewer.",
        ),
    ] = None
    """
    DEPRECATED. Proxying trust between users in a domain should use go/flex-orgs-platform. For more info see: http://doc/18i0-C7vWcz2UuXYBsmulnriVCK3_EuMPpRlPa2OmMHw#heading=h.dobotdwx25kg Indicates whether the profile owner is in the same domain as the viewer.
    """

    incoming_block_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoIncomingBlockTypeItem]],
        FieldMetadata(alias="incomingBlockType"),
        pydantic.Field(
            alias="incomingBlockType", description="Indicates whether this person is blocking the profile owner."
        ),
    ] = None
    """
    Indicates whether this person is blocking the profile owner.
    """

    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    object_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoObjectType],
        FieldMetadata(alias="objectType"),
        pydantic.Field(alias="objectType", description="DEPRECATED."),
    ] = None
    """
    DEPRECATED.
    """

    owner_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ownerId"),
        pydantic.Field(
            alias="ownerId", description="The Focus-obfuscated Gaia ID of the profile owner (go/obfuscated-ids)."
        ),
    ] = None
    """
    The Focus-obfuscated Gaia ID of the profile owner (go/obfuscated-ids).
    """

    owner_user_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoOwnerUserTypeItem]],
        FieldMetadata(alias="ownerUserType"),
        pydantic.Field(alias="ownerUserType"),
    ] = None
    plus_page_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoPlusPageType],
        FieldMetadata(alias="plusPageType"),
        pydantic.Field(alias="plusPageType", description="DEPRECATED. Please use `person.plus_page_info` instead."),
    ] = None
    """
    DEPRECATED. Please use `person.plus_page_info` instead.
    """

    profile_owner_stats: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiProfileOwnerStats],
        FieldMetadata(alias="profileOwnerStats"),
        pydantic.Field(
            alias="profileOwnerStats", description="Stats/counters pertaining to followers and incoming edges."
        ),
    ] = None
    """
    Stats/counters pertaining to followers and incoming edges.
    """

    unjoined_email_certificates: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiEmail]],
        FieldMetadata(alias="unjoinedEmailCertificates"),
        pydantic.Field(
            alias="unjoinedEmailCertificates",
            description="Returned only when explicitly requested in the request mask as read_only_profile_info.unjoined_email_certificates. Equivalent to fetching the Emails & the Email Certificates with the acls ignored.",
        ),
    ] = None
    """
    Returned only when explicitly requested in the request mask as read_only_profile_info.unjoined_email_certificates. Equivalent to fetching the Emails & the Email Certificates with the acls ignored.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
