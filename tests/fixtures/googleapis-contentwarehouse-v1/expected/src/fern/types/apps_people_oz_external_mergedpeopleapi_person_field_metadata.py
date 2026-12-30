

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_additional_container_info import (
    AppsPeopleOzExternalMergedpeopleapiAdditionalContainerInfo,
)
from .apps_people_oz_external_mergedpeopleapi_affinity import AppsPeopleOzExternalMergedpeopleapiAffinity
from .apps_people_oz_external_mergedpeopleapi_deduped_container_info import (
    AppsPeopleOzExternalMergedpeopleapiDedupedContainerInfo,
)
from .apps_people_oz_external_mergedpeopleapi_edge_key_info import AppsPeopleOzExternalMergedpeopleapiEdgeKeyInfo
from .apps_people_oz_external_mergedpeopleapi_field_acl import AppsPeopleOzExternalMergedpeopleapiFieldAcl
from .apps_people_oz_external_mergedpeopleapi_match_info import AppsPeopleOzExternalMergedpeopleapiMatchInfo
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata_contact_visibility_item import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContactVisibilityItem,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata_container import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata_container_type import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainerType,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata_visibility import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataVisibility,
)
from .apps_people_oz_external_mergedpeopleapi_product_metadata import AppsPeopleOzExternalMergedpeopleapiProductMetadata


class AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata(UniversalBaseModel):
    """
    Metadata for a single Person field. See go/understanding-merged-person
    """

    acl_choices: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiFieldAcl]],
        FieldMetadata(alias="aclChoices"),
        pydantic.Field(
            alias="aclChoices",
            description='When the container is PROFILE/DOMAIN_PROFILE and the profile owner is the requester, this read-only, synthesized field indicates which ACLs the user is allowed to set on the profile field. This is distinct from field_acl, which is the field\'s currently set ACL. field_acl will always be a valid ACL choice, except for the case of default synthesized profile fields like monogram profile photos. For those, field_acl does not represent a user-set field ACL, so it may or may not be a valid choice. In all cases, default_acl_choice will always be a valid choice. This is currently only populated on the photo field when the "person.photo.metadata.acl_choices" mask is set.',
        ),
    ] = None
    """
    When the container is PROFILE/DOMAIN_PROFILE and the profile owner is the requester, this read-only, synthesized field indicates which ACLs the user is allowed to set on the profile field. This is distinct from field_acl, which is the field's currently set ACL. field_acl will always be a valid ACL choice, except for the case of default synthesized profile fields like monogram profile photos. For those, field_acl does not represent a user-set field ACL, so it may or may not be a valid choice. In all cases, default_acl_choice will always be a valid choice. This is currently only populated on the photo field when the "person.photo.metadata.acl_choices" mask is set.
    """

    additional_container_info: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAdditionalContainerInfo],
        FieldMetadata(alias="additionalContainerInfo"),
        pydantic.Field(
            alias="additionalContainerInfo", description="Additional information about the container of this field."
        ),
    ] = None
    """
    Additional information about the container of this field.
    """

    affinity: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiAffinity]] = pydantic.Field(default=None)
    """
    For field-level affinity scores. The affinity between the requester and this particular field in the Person (e.g., frequency of calling a particular phone number).
    """

    contact_visibility: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContactVisibilityItem]],
        FieldMetadata(alias="contactVisibility"),
        pydantic.Field(
            alias="contactVisibility",
            description="Each field can have different visibility settings Only returned when explicitly requested.",
        ),
    ] = None
    """
    Each field can have different visibility settings Only returned when explicitly requested.
    """

    container: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainer] = pydantic.Field(
        default=None
    )
    """
    DEPRECATED. Use container_type instead. Having the Container be an enum at the PFM message level causes circular dependency when other types try to refer to it. It breaks javascript build targets.
    """

    container_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="containerId"),
        pydantic.Field(
            alias="containerId",
            description="DEPRECATED. Use encoded_container_id instead. The numeric id of the data source. The id is only unique within a single container type. This is only set when the id of the container is numeric, e.g. contact id.",
        ),
    ] = None
    """
    DEPRECATED. Use encoded_container_id instead. The numeric id of the data source. The id is only unique within a single container type. This is only set when the id of the container is numeric, e.g. contact id.
    """

    container_primary: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="containerPrimary"),
        pydantic.Field(
            alias="containerPrimary",
            description="Indicates if this field is the primary field for the container and container_id.",
        ),
    ] = None
    """
    Indicates if this field is the primary field for the container and container_id.
    """

    container_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataContainerType],
        FieldMetadata(alias="containerType"),
        pydantic.Field(alias="containerType", description="The source for the data in the field."),
    ] = None
    """
    The source for the data in the field.
    """

    cross_device_allowed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="crossDeviceAllowed"),
        pydantic.Field(
            alias="crossDeviceAllowed",
            description="True if this field can be used on other devices than the one it originated from. Assigned by the server. Currently only used for device contacts.",
        ),
    ] = None
    """
    True if this field can be used on other devices than the one it originated from. Assigned by the server. Currently only used for device contacts.
    """

    default_acl_choice: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldAcl],
        FieldMetadata(alias="defaultAclChoice"),
        pydantic.Field(
            alias="defaultAclChoice",
            description='When the container is PROFILE/DOMAIN_PROFILE and the profile owner is the requester, this read-only, synthesized field contains the default ACL choice. This can be used to select a preferred choice from acl_choices. Generally, default_acl_choice should only be preferred for default synthesized profile fields like monogram profile photos. Otherwise, the existing field_acl should be preferred. This is currently only populated on the photo field when the "person.photo.metadata.acl_choices" mask is set.',
        ),
    ] = None
    """
    When the container is PROFILE/DOMAIN_PROFILE and the profile owner is the requester, this read-only, synthesized field contains the default ACL choice. This can be used to select a preferred choice from acl_choices. Generally, default_acl_choice should only be preferred for default synthesized profile fields like monogram profile photos. Otherwise, the existing field_acl should be preferred. This is currently only populated on the photo field when the "person.photo.metadata.acl_choices" mask is set.
    """

    deprecated_contact_container_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deprecatedContactContainerId"),
        pydantic.Field(
            alias="deprecatedContactContainerId",
            description="DEPRECATED. Use container_id. Not populated or used at all.",
        ),
    ] = None
    """
    DEPRECATED. Use container_id. Not populated or used at all.
    """

    edge_key: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="edgeKey"),
        pydantic.Field(
            alias="edgeKey",
            description="Field is an edge key for this person. Modifying it breaks the link between data sources. This is equivalent to edge_key_info having at least one entry with materialized = true.",
        ),
    ] = None
    """
    Field is an edge key for this person. Modifying it breaks the link between data sources. This is equivalent to edge_key_info having at least one entry with materialized = true.
    """

    edge_key_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiEdgeKeyInfo]],
        FieldMetadata(alias="edgeKeyInfo"),
        pydantic.Field(
            alias="edgeKeyInfo",
            description="Edges that this field creates. This includes all edges and not necessarily just the edge relevant to the joined entities.",
        ),
    ] = None
    """
    Edges that this field creates. This includes all edges and not necessarily just the edge relevant to the joined entities.
    """

    encoded_container_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encodedContainerId"),
        pydantic.Field(
            alias="encodedContainerId",
            description="The encoded id of the data source. The id is only unique within a single container type. This field correlates to person.metadata.identity_info.source_id.id. This field may not be populated in some special cases, where the id is not visible to the querying user. e.g. ListAutocompletions with full phone number query. For value format, see google3/social/graph/api/proto/main_merged_person.proto?q=symbol:SourceIdentity.id",
        ),
    ] = None
    """
    The encoded id of the data source. The id is only unique within a single container type. This field correlates to person.metadata.identity_info.source_id.id. This field may not be populated in some special cases, where the id is not visible to the querying user. e.g. ListAutocompletions with full phone number query. For value format, see google3/social/graph/api/proto/main_merged_person.proto?q=symbol:SourceIdentity.id
    """

    field_acl: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiFieldAcl],
        FieldMetadata(alias="fieldAcl"),
        pydantic.Field(
            alias="fieldAcl",
            description="When the container is PROFILE and the profile owner is the requester, this field indicates how the profile field is accessible.",
        ),
    ] = None
    """
    When the container is PROFILE and the profile owner is the requester, this field indicates how the profile field is accessible.
    """

    last_update_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUpdateTime"),
        pydantic.Field(
            alias="lastUpdateTime",
            description="Indicates the time that the field was added or last edited. Currently this is populated for: (1) person.birthday with ContainerType PROFILE, DOMAIN_PROFILE or ACCOUNT. (2) person.name, person.address, person.relation, person.email and person.phone with ContainerType CONTACT_ANNOTATION;",
        ),
    ] = None
    """
    Indicates the time that the field was added or last edited. Currently this is populated for: (1) person.birthday with ContainerType PROFILE, DOMAIN_PROFILE or ACCOUNT. (2) person.name, person.address, person.relation, person.email and person.phone with ContainerType CONTACT_ANNOTATION;
    """

    matching_info: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiMatchInfo]],
        FieldMetadata(alias="matchingInfo"),
        pydantic.Field(
            alias="matchingInfo", description="The matching informations if there was a query against this field."
        ),
    ] = None
    """
    The matching informations if there was a query against this field.
    """

    other_deduped_containers: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiDedupedContainerInfo]],
        FieldMetadata(alias="otherDedupedContainers"),
        pydantic.Field(
            alias="otherDedupedContainers",
            description="When deduping fields by value, list of containers of the fields that where deduped.",
        ),
    ] = None
    """
    When deduping fields by value, list of containers of the fields that where deduped.
    """

    primary: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, indicates this field is the Person's primary field eg. Contact, and (Profile) Person could have different Name fields, and the Name represented by the Person is primary. For selecting a primary field from RepeatedFields within a Person, use container_primary.
    """

    product_metadata: typing_extensions.Annotated[
        typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiProductMetadata]],
        FieldMetadata(alias="productMetadata"),
        pydantic.Field(
            alias="productMetadata",
            description="The product(s) that generated the data in this field. Empty is equivalent to DEFAULT. ST_USER_METADATA",
        ),
    ] = None
    """
    The product(s) that generated the data in this field. Empty is equivalent to DEFAULT. ST_USER_METADATA
    """

    verified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether this is a verified field. It is synthesized from verification and is read-only. If there is at least one verification with status PASSED, the field is considered verified. Currently this is applicable to address, email, name, and phone for PROFILE and DOMAIN_PROFILE. Use .metadata.verified in the request mask.
    """

    visibility: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataVisibility] = pydantic.Field(
        default=None
    )
    """
    Currently, only people.get may set this value
    """

    writeable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the field is writeable to the requester.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
