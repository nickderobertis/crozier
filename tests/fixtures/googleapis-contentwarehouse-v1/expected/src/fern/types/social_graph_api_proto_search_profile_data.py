

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_search_profile_education import SocialGraphApiProtoSearchProfileEducation
from .social_graph_api_proto_search_profile_entity import SocialGraphApiProtoSearchProfileEntity
from .social_graph_api_proto_search_profile_location import SocialGraphApiProtoSearchProfileLocation
from .social_graph_api_proto_search_profile_metadata import SocialGraphApiProtoSearchProfileMetadata
from .social_graph_api_proto_search_profile_social_link import SocialGraphApiProtoSearchProfileSocialLink
from .social_graph_api_proto_search_profile_workplace import SocialGraphApiProtoSearchProfileWorkplace


class SocialGraphApiProtoSearchProfileData(UniversalBaseModel):
    """
    Data contained in every search profile. go/janata-profile-in-sgbe.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A free-text summary that the user inputs. E.g. "Coder by day, jazz guitarist by night."
    """

    education: typing.Optional[typing.List[SocialGraphApiProtoSearchProfileEducation]] = None
    interest: typing.Optional[typing.List[SocialGraphApiProtoSearchProfileEntity]] = None
    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Indicates the language of this search profile. Use ISO-639 2-letter language code to specifying the language that this profile is created in.
    """

    location: typing.Optional[typing.List[SocialGraphApiProtoSearchProfileLocation]] = None
    metadata: typing.Optional[SocialGraphApiProtoSearchProfileMetadata] = None
    occupation: typing.Optional[typing.List[SocialGraphApiProtoSearchProfileEntity]] = None
    public_email: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="publicEmail"),
        pydantic.Field(
            alias="publicEmail",
            description='This is the email that the user has chosen to display on their "SearchCard" publicly.',
        ),
    ] = None
    """
    This is the email that the user has chosen to display on their "SearchCard" publicly.
    """

    public_phone_number: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="publicPhoneNumber"),
        pydantic.Field(
            alias="publicPhoneNumber",
            description='This is the phone number that the user has chosen to display on their "SearchCard" publicly.',
        ),
    ] = None
    """
    This is the phone number that the user has chosen to display on their "SearchCard" publicly.
    """

    social_link: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialGraphApiProtoSearchProfileSocialLink]],
        FieldMetadata(alias="socialLink"),
        pydantic.Field(alias="socialLink"),
    ] = None
    website: typing.Optional[typing.List[str]] = None
    workplace: typing.Optional[typing.List[SocialGraphApiProtoSearchProfileWorkplace]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
