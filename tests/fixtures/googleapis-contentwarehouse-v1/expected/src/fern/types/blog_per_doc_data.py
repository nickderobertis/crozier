

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .blog_per_doc_data_outlinks import BlogPerDocDataOutlinks
from .blogsearch_conversation_tree import BlogsearchConversationTree
from .proto2bridge_message_set import Proto2BridgeMessageSet


class BlogPerDocData(UniversalBaseModel):
    """
    Additional data for Blog/Posts
    """

    blogurl_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="blogurlFp"),
        pydantic.Field(alias="blogurlFp", description="used for blogurl crowding."),
    ] = None
    """
    used for blogurl crowding.
    """

    client_spamminess: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="clientSpamminess"),
        pydantic.Field(
            alias="clientSpamminess",
            description="This score captures how spammy the client is that the micropost was created with. The higher the score the worse.",
        ),
    ] = None
    """
    This score captures how spammy the client is that the micropost was created with. The higher the score the worse.
    """

    conv_tree: typing_extensions.Annotated[
        typing.Optional[BlogsearchConversationTree],
        FieldMetadata(alias="convTree"),
        pydantic.Field(
            alias="convTree",
            description="For the threaded conversation view. Only populated in docs with provider type SYNTHETIC_CONVERSATION_DOC.",
        ),
    ] = None
    """
    For the threaded conversation view. Only populated in docs with provider type SYNTHETIC_CONVERSATION_DOC.
    """

    copycat_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="copycatScore"), pydantic.Field(alias="copycatScore")
    ] = None
    doc_quality_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="docQualityScore"), pydantic.Field(alias="docQualityScore")
    ] = None
    is_syntactic_reshare: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSyntacticReshare"),
        pydantic.Field(
            alias="isSyntacticReshare",
            description='A syntactic reshare is a document that is * created from an original and shared with friends and * we detect this resharing property by syntactically parsing the doc. . For example, a retweet is an example of a syntactic_reshare because we can detect that it\'s a reshare by grepping for "RT @".',
        ),
    ] = None
    """
    A syntactic reshare is a document that is * created from an original and shared with friends and * we detect this resharing property by syntactically parsing the doc. . For example, a retweet is an example of a syntactic_reshare because we can detect that it's a reshare by grepping for "RT @".
    """

    microblog_quality_expt_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="microblogQualityExptData"),
        pydantic.Field(
            alias="microblogQualityExptData",
            description="Experimental data for quality experiments. This will NOT be populated in prod, but we will use this for experiments.",
        ),
    ] = None
    """
    Experimental data for quality experiments. This will NOT be populated in prod, but we will use this for experiments.
    """

    num_mentions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numMentions"),
        pydantic.Field(
            alias="numMentions",
            description="For replies/reshares. num_mentions = number of times the pattern @foo appears in the document.",
        ),
    ] = None
    """
    For replies/reshares. num_mentions = number of times the pattern @foo appears in the document.
    """

    outlinks: typing.Optional[typing.List[BlogPerDocDataOutlinks]] = None
    post_content_fingerprint: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="postContentFingerprint"),
        pydantic.Field(
            alias="postContentFingerprint",
            description="The fingerprint for the body text of the microblog post. It is copied from MicroBlogPost.post_content_fingerprint.",
        ),
    ] = None
    """
    The fingerprint for the body text of the microblog post. It is copied from MicroBlogPost.post_content_fingerprint.
    """

    quality_score: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="qualityScore"), pydantic.Field(alias="qualityScore")
    ] = None
    spam_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="spamScore"),
        pydantic.Field(alias="spamScore", description="Blog scoring signals."),
    ] = None
    """
    Blog scoring signals.
    """

    universal_whitelisted: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="universalWhitelisted"), pydantic.Field(alias="universalWhitelisted")
    ] = None
    user_quality_score: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="userQualityScore"),
        pydantic.Field(
            alias="userQualityScore", description="User and doc quality scores for updates (aka microposts)."
        ),
    ] = None
    """
    User and doc quality scores for updates (aka microposts).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
