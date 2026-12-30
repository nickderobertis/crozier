

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_about_me_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_caller_id_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_g_pay_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiGPayExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_gplus_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiGplusExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_hangouts_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_maps_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiMapsExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_play_games_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_web_contacts_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiWebContactsExtendedData,
)
from .apps_people_oz_external_mergedpeopleapi_youtube_extended_data import (
    AppsPeopleOzExternalMergedpeopleapiYoutubeExtendedData,
)
from .social_graph_wire_proto_peopleapi_extension_apps_waldo_extended_data import (
    SocialGraphWireProtoPeopleapiExtensionAppsWaldoExtendedData,
)
from .social_graph_wire_proto_peopleapi_extension_dynamite_extended_data import (
    SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedData,
)
from .social_graph_wire_proto_peopleapi_extension_paisa_extended_data import (
    SocialGraphWireProtoPeopleapiExtensionPaisaExtendedData,
)
from .social_graph_wire_proto_peopleapi_extension_people_stack_extended_data import (
    SocialGraphWireProtoPeopleapiExtensionPeopleStackExtendedData,
)
from .social_graph_wire_proto_peopleapi_extension_people_stack_person_extended_data import (
    SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedData,
)


class AppsPeopleOzExternalMergedpeopleapiPersonExtendedData(UniversalBaseModel):
    """
    Extension data for the whole person entity.
    """

    about_me_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedData],
        FieldMetadata(alias="aboutMeExtendedData"),
        pydantic.Field(alias="aboutMeExtendedData", description="For use by AboutMe and SmartProfile clients."),
    ] = None
    """
    For use by AboutMe and SmartProfile clients.
    """

    apps_waldo_extended_data: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionAppsWaldoExtendedData],
        FieldMetadata(alias="appsWaldoExtendedData"),
        pydantic.Field(
            alias="appsWaldoExtendedData", description="For use with Apps Waldo Availability Data extension"
        ),
    ] = None
    """
    For use with Apps Waldo Availability Data extension
    """

    caller_id_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedData],
        FieldMetadata(alias="callerIdExtendedData"),
        pydantic.Field(alias="callerIdExtendedData", description="For use with caller ID extension"),
    ] = None
    """
    For use with caller ID extension
    """

    contacts_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiWebContactsExtendedData],
        FieldMetadata(alias="contactsExtendedData"),
        pydantic.Field(alias="contactsExtendedData", description="For use with Contacts extension."),
    ] = None
    """
    For use with Contacts extension.
    """

    domain_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="domainName"),
        pydantic.Field(
            alias="domainName",
            description="Hosted domain this person is a member of. The domain_name is also returned as part of the person's ReadOnlyProfileInfo, so requesting it via this extension is no longer necessary.",
        ),
    ] = None
    """
    Hosted domain this person is a member of. The domain_name is also returned as part of the person's ReadOnlyProfileInfo, so requesting it via this extension is no longer necessary.
    """

    dynamite_extended_data: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionDynamiteExtendedData],
        FieldMetadata(alias="dynamiteExtendedData"),
        pydantic.Field(alias="dynamiteExtendedData", description="For use with Dynamite extension."),
    ] = None
    """
    For use with Dynamite extension.
    """

    gpay_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiGPayExtendedData],
        FieldMetadata(alias="gpayExtendedData"),
        pydantic.Field(alias="gpayExtendedData", description="For use with Google Pay extension."),
    ] = None
    """
    For use with Google Pay extension.
    """

    gplus_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiGplusExtendedData],
        FieldMetadata(alias="gplusExtendedData"),
        pydantic.Field(alias="gplusExtendedData", description="For use with Google+ extension."),
    ] = None
    """
    For use with Google+ extension.
    """

    hangouts_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedData],
        FieldMetadata(alias="hangoutsExtendedData"),
        pydantic.Field(alias="hangoutsExtendedData", description="For use with Hangouts extension."),
    ] = None
    """
    For use with Hangouts extension.
    """

    is_placeholder: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPlaceholder"),
        pydantic.Field(
            alias="isPlaceholder",
            description="For use with gmail extensions and lookup by email. If true, no person was actually found using the specified email address, but we want to return TLS info about the email address regardless.",
        ),
    ] = None
    """
    For use with gmail extensions and lookup by email. If true, no person was actually found using the specified email address, but we want to return TLS info about the email address regardless.
    """

    maps_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiMapsExtendedData],
        FieldMetadata(alias="mapsExtendedData"),
        pydantic.Field(alias="mapsExtendedData", description="For use with Maps extension."),
    ] = None
    """
    For use with Maps extension.
    """

    paisa_extended_data: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPaisaExtendedData],
        FieldMetadata(alias="paisaExtendedData"),
        pydantic.Field(alias="paisaExtendedData", description="For use with Paisa extension"),
    ] = None
    """
    For use with Paisa extension
    """

    people_stack_extended_data: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPeopleStackExtendedData],
        FieldMetadata(alias="peopleStackExtendedData"),
        pydantic.Field(
            alias="peopleStackExtendedData",
            description="DEPRECATED: Use people_stack_person_extended_data instead. For use with PeopleStack extension.",
        ),
    ] = None
    """
    DEPRECATED: Use people_stack_person_extended_data instead. For use with PeopleStack extension.
    """

    people_stack_person_extended_data: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedData],
        FieldMetadata(alias="peopleStackPersonExtendedData"),
        pydantic.Field(alias="peopleStackPersonExtendedData", description="For use with PeopleStack extension."),
    ] = None
    """
    For use with PeopleStack extension.
    """

    play_games_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiPlayGamesExtendedData],
        FieldMetadata(alias="playGamesExtendedData"),
        pydantic.Field(
            alias="playGamesExtendedData",
            description="For use with Play Games Product Profile extension. See go/jam-games-profile. The play games profile will be returned only for profile-centric requests.",
        ),
    ] = None
    """
    For use with Play Games Product Profile extension. See go/jam-games-profile. The play games profile will be returned only for profile-centric requests.
    """

    tls_is_placeholder: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="tlsIsPlaceholder"),
        pydantic.Field(
            alias="tlsIsPlaceholder",
            description="For use with the TLS extension and lookup by email. If true, no person was actually found using the specified email address, but we want to return TLS info about the email address regardless. DEPRECATED: Use is_placeholder instead.",
        ),
    ] = None
    """
    For use with the TLS extension and lookup by email. If true, no person was actually found using the specified email address, but we want to return TLS info about the email address regardless. DEPRECATED: Use is_placeholder instead.
    """

    youtube_extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiYoutubeExtendedData],
        FieldMetadata(alias="youtubeExtendedData"),
        pydantic.Field(alias="youtubeExtendedData", description="For use with Youtube extension."),
    ] = None
    """
    For use with Youtube extension.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
