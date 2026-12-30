

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_product_profile_failure import (
    AppsPeopleOzExternalMergedpeopleapiProductProfileFailure,
)


class AppsPeopleOzExternalMergedpeopleapiMapsExtendedData(UniversalBaseModel):
    """
    Extension data for use in Maps Product Profile.
    """

    failure: typing.Optional[AppsPeopleOzExternalMergedpeopleapiProductProfileFailure] = pydantic.Field(default=None)
    """
    Failure type if there is an error when fetching product profile data.
    """

    followee_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="followeeCount"),
        pydantic.Field(alias="followeeCount", description="Number of people the user is following."),
    ] = None
    """
    Number of people the user is following.
    """

    follower_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="followerCount"),
        pydantic.Field(alias="followerCount", description="Number of people who are following the user."),
    ] = None
    """
    Number of people who are following the user.
    """

    num_contributions: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numContributions"),
        pydantic.Field(
            alias="numContributions", description="Sum of creators contributions i.e. reviews, rating, questions, etc."
        ),
    ] = None
    """
    Sum of creators contributions i.e. reviews, rating, questions, etc.
    """

    profile_photo_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profilePhotoUrl"),
        pydantic.Field(
            alias="profilePhotoUrl",
            description="The user's profile photo that might have a badge rendered at the corner if the user is eligible for a badge.",
        ),
    ] = None
    """
    The user's profile photo that might have a badge rendered at the corner if the user is eligible for a badge.
    """

    tagline: typing.Optional[str] = pydantic.Field(default=None)
    """
    A user's bio, or tagline.
    """

    topic_expertise: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="topicExpertise"),
        pydantic.Field(
            alias="topicExpertise",
            description="A topic that creator has expertise in. This will be in the format: emoji associated with the topic, display name of the topic, topic score",
        ),
    ] = None
    """
    A topic that creator has expertise in. This will be in the format: emoji associated with the topic, display name of the topic, topic score
    """

    user_caption: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userCaption"),
        pydantic.Field(
            alias="userCaption",
            description="A user's caption displayed under the user name on their profile page i.e. 'Local Guide Level 8'",
        ),
    ] = None
    """
    A user's caption displayed under the user name on their profile page i.e. 'Local Guide Level 8'
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
