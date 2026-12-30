

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .social_graph_api_proto_display_name_source import SocialGraphApiProtoDisplayNameSource
from .social_graph_api_proto_pronunciations import SocialGraphApiProtoPronunciations


class AppsPeopleOzExternalMergedpeopleapiName(UniversalBaseModel):
    """
    See go/people-api-howto:names for an overview of name usage in PeopleAPI. The `unstructured_name` field contains a free form name value. The `given_name`, `middle_name`, `family_name`, etc, fields contain the structured name. For CONTACT mutates, (i.e. when Name.metadata.container is CONTACT), it is recommended for clients to set either the `unstructured_name` or the set of structured name fields, not both. * When only the `unstructured_name` is set, it is parsed to produce a best-guess set of structured name values for the `given_name`, `family_name`, etc. * When only the structured name fields are set, the various values are combined to produce an `unstructured_name`. * When both are set, the `unstructured_name` is saved as-is and the structured name fields are saved as-is. This may be confusing as they might not "match". For PROFILE mutates, (i.e. when Name.metadata.container is PROFILE), it is _required_ for clients to use the structured name fields as the unstructured field value is ignored on write. The unstructured name fields are generated for convenience on read. For DEVICE_CONTACTS, see b/156020778.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(
            alias="displayName",
            description='Read-only. A name synthesized based on `unstructured_name` and the structured name fields. Example: "John Smith" If a language code is passed in the side channel using http://cs/symbol:framework.rpc.DeprecatedPropagatedLanguageCode.value or http://cs/symbol:google.rpc.context.OriginContext.accept_language and the name does not have `honorific_prefix`, `middle_name`, or `honorific_suffix` set, the language code will be used to format `display_name`. If `include_account_locale` is set on the `MergePersonSourceOptions` and a language code is not passed in the side channel. The language code from go/uls will be used as the language code for formatting `display_name`.',
        ),
    ] = None
    """
    Read-only. A name synthesized based on `unstructured_name` and the structured name fields. Example: "John Smith" If a language code is passed in the side channel using http://cs/symbol:framework.rpc.DeprecatedPropagatedLanguageCode.value or http://cs/symbol:google.rpc.context.OriginContext.accept_language and the name does not have `honorific_prefix`, `middle_name`, or `honorific_suffix` set, the language code will be used to format `display_name`. If `include_account_locale` is set on the `MergePersonSourceOptions` and a language code is not passed in the side channel. The language code from go/uls will be used as the language code for formatting `display_name`.
    """

    display_name_last_first: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayNameLastFirst"),
        pydantic.Field(
            alias="displayNameLastFirst",
            description='Read-only. A name synthesized based on `unstructured_name` and the structured name fields with the last name first. Example: "Smith, John"',
        ),
    ] = None
    """
    Read-only. A name synthesized based on `unstructured_name` and the structured name fields with the last name first. Example: "Smith, John"
    """

    display_name_source: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoDisplayNameSource],
        FieldMetadata(alias="displayNameSource"),
        pydantic.Field(alias="displayNameSource", description="Read-only. The source of the display name."),
    ] = None
    """
    Read-only. The source of the display name.
    """

    family_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="familyName"), pydantic.Field(alias="familyName")
    ] = None
    formatted_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="formattedName"),
        pydantic.Field(alias="formattedName", description="DEPRECATED(b/70571931). Use `unstructured_name` instead."),
    ] = None
    """
    DEPRECATED(b/70571931). Use `unstructured_name` instead.
    """

    given_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="givenName"), pydantic.Field(alias="givenName")
    ] = None
    honorific_prefix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="honorificPrefix"), pydantic.Field(alias="honorificPrefix")
    ] = None
    honorific_suffix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="honorificSuffix"), pydantic.Field(alias="honorificSuffix")
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    middle_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="middleName"), pydantic.Field(alias="middleName")
    ] = None
    pronunciations: typing.Optional[SocialGraphApiProtoPronunciations] = pydantic.Field(default=None)
    """
    This field is stored in contact annotations and merged at read-time. It is available with CONTACT_ANNOTATION container type at read time.
    """

    short_display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortDisplayName"),
        pydantic.Field(
            alias="shortDisplayName",
            description="NOTE: this is currently NOT IMPLEMENTED due to changed priorities. Clients usually rely on \"first name\" instead, when a short name is needed. Read-only. A possibly shorter version of the user's name. - The purpose of this field is to address the needs of UIs where a full display name might be too large to fit. Instead of relying on `first_name`, which might not be present, `short_display_name` is preferred. - This is only available for PROFILE and DOMAIN_PROFILE container types. - About the actual content in this field: will be the first name when it's visible to the requester, or the same as `display_name`, otherwise. A sample scenario where the first name may not be visible is when the limited profile is returned. For more info, see: http://shortn/_9iV7TJ33la",
        ),
    ] = None
    """
    NOTE: this is currently NOT IMPLEMENTED due to changed priorities. Clients usually rely on "first name" instead, when a short name is needed. Read-only. A possibly shorter version of the user's name. - The purpose of this field is to address the needs of UIs where a full display name might be too large to fit. Instead of relying on `first_name`, which might not be present, `short_display_name` is preferred. - This is only available for PROFILE and DOMAIN_PROFILE container types. - About the actual content in this field: will be the first name when it's visible to the requester, or the same as `display_name`, otherwise. A sample scenario where the first name may not be visible is when the limited profile is returned. For more info, see: http://shortn/_9iV7TJ33la
    """

    unstructured_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="unstructuredName"),
        pydantic.Field(
            alias="unstructuredName",
            description="The free form name value. For contact mutates it is recommended for clients to set either the `unstructured_name` or the set of structured name fields, not both.",
        ),
    ] = None
    """
    The free form name value. For contact mutates it is recommended for clients to set either the `unstructured_name` or the set of structured name fields, not both.
    """

    yomi_family_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="yomiFamilyName"), pydantic.Field(alias="yomiFamilyName")
    ] = None
    yomi_full_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="yomiFullName"), pydantic.Field(alias="yomiFullName")
    ] = None
    yomi_given_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="yomiGivenName"), pydantic.Field(alias="yomiGivenName")
    ] = None
    yomi_honorific_prefix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="yomiHonorificPrefix"), pydantic.Field(alias="yomiHonorificPrefix")
    ] = None
    yomi_honorific_suffix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="yomiHonorificSuffix"), pydantic.Field(alias="yomiHonorificSuffix")
    ] = None
    yomi_middle_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="yomiMiddleName"), pydantic.Field(alias="yomiMiddleName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
