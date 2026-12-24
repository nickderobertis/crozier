

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VotingModel(UniversalBaseModel):
    """
    model for voting.
    """

    show_votes: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showVotes"),
        pydantic.Field(alias="showVotes", description="Gets or sets show votes."),
    ] = None
    """
    Gets or sets show votes.
    """

    up_votes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="upVotes"),
        pydantic.Field(alias="upVotes", description="Gets or sets success."),
    ] = None
    """
    Gets or sets success.
    """

    down_votes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="downVotes"),
        pydantic.Field(alias="downVotes", description="Gets or sets down votes."),
    ] = None
    """
    Gets or sets down votes.
    """

    can_vote: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="canVote"),
        pydantic.Field(alias="canVote", description="Gets or sets can vote."),
    ] = None
    """
    Gets or sets can vote.
    """

    user_vote: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="userVote"),
        pydantic.Field(alias="userVote", description="Gets or sets user vote."),
    ] = None
    """
    Gets or sets user vote.
    """

    has_voted: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasVoted"),
        pydantic.Field(alias="hasVoted", description="Gets UserVote."),
    ] = None
    """
    Gets UserVote.
    """

    vote_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="voteCount"),
        pydantic.Field(alias="voteCount", description="The total number of votes"),
    ] = None
    """
    The total number of votes
    """

    up_vote_percent: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="upVotePercent"),
        pydantic.Field(alias="upVotePercent", description="The percentage of total votes that have been UpVotes"),
    ] = None
    """
    The percentage of total votes that have been UpVotes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
