

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_coscam_easy_restrict_definition import ResearchScamCoscamEasyRestrictDefinition
from .research_scam_coscam_restrict_definition import ResearchScamCoscamRestrictDefinition
from .research_scam_coscam_restrict_tokens_v2 import ResearchScamCoscamRestrictTokensV2
from .research_scam_v3restrict import ResearchScamV3Restrict


class ResearchScamGenericFeatureVectorRestrictTokens(UniversalBaseModel):
    """
    copybara:strip_begin RestrictTokens - used to perform "restricted searches" where boolean rules are used to filter the subset of the database eligible for matching. We currently support V1 and V3 restrict systems. V3 restrict is a superset of V1 restrict. New users are encouraged to use V3 directly for its rich features and cleaner semantics. See the document go/scam-v3-restricts, or read the comments in //research/scam/proto/restricts.proto for details. Nevertheless, V1 restrict is still supported by ScaM team. There's some minor tradeoff of performance between V1 and V3. User may prefer V1 over V3 if performance is the first priority. However, the CPU cost between V1 and V3 should be very minor. --------------------------------------------------------------------------- The semantics of V1 restrict is described below: V1 "forward" restricts: The dataset defines a many:many mapping between the database points and a token space. Each token names a set of tokens and each database point is a member of zero-to-many tokens. Queries specify zero-to-many whitelist and blacklist tokens that activate database points according to the following rules: * If whitelist_token is populated, the search will be restricted to points named by at least one whitelist token. If whitelist_token is empty, all points are whitelisted by default. * If blacklist_token is populated, it overrides the whitelist. Points named by a blacklisted token are *not* searched. * Note that, if neither whitelist_token nor blacklist_token is populated, the search remains unrestricted. --------------------------------------------------------------------------- V1 "reverse" restricts: Each database point is whitelisted and/or blacklisted for zero or more tokens, specified by whitelist_token and blacklist_token fields. Each query specifies zero or more tokens, and the same rules apply: * If a point's whitelist_token is populated, the point will only be searched if the query has at least one matching whitelist token. If whitelist_token is empty, the point is always whitelisted by default. * If a point's blacklist_token is populated, it overrides the whitelist. The point will be ignored for any query with a matching blacklist token. * Note that, if neither whitelist_token nor blacklist_token is populated, the point will always be searched. NEXT ID TO USE: 9
    """

    blacklist_token: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="blacklistToken"), pydantic.Field(alias="blacklistToken")
    ] = None
    definition: typing.Optional[ResearchScamCoscamRestrictDefinition] = pydantic.Field(default=None)
    """
    DEPRECATED
    """

    easy_definition: typing_extensions.Annotated[
        typing.Optional[ResearchScamCoscamEasyRestrictDefinition],
        FieldMetadata(alias="easyDefinition"),
        pydantic.Field(alias="easyDefinition", description="DEPRECATED"),
    ] = None
    """
    DEPRECATED
    """

    token_membership: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="tokenMembership"),
        pydantic.Field(
            alias="tokenMembership",
            description='B) Token Definitions (V1 Restricts) In "forward" mode: defined on database points In "reverse" mode: defined on queries',
        ),
    ] = None
    """
    B) Token Definitions (V1 Restricts) In "forward" mode: defined on database points In "reverse" mode: defined on queries
    """

    tokens: typing.Optional[ResearchScamCoscamRestrictTokensV2] = pydantic.Field(default=None)
    """
    DEPRECATED
    """

    v3: typing.Optional[ResearchScamV3Restrict] = pydantic.Field(default=None)
    """
    Only ONE of the following sections should be used: A) V3 restricts. Defined in //research/scam/proto/restricts.proto
    """

    v3compatible_namespace: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="v3CompatibleNamespace"),
        pydantic.Field(
            alias="v3CompatibleNamespace",
            description="If this field is not empty, when query is in V1 restricts while database is in V3 restricts, SCaM will update V1 query to V3 automatically instead of sending error messages. When updating query from V1 to V3, SCaM server will use this field to fillin the 'namespace' field.",
        ),
    ] = None
    """
    If this field is not empty, when query is in V1 restricts while database is in V3 restricts, SCaM will update V1 query to V3 automatically instead of sending error messages. When updating query from V1 to V3, SCaM server will use this field to fillin the 'namespace' field.
    """

    whitelist_token: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="whitelistToken"),
        pydantic.Field(
            alias="whitelistToken",
            description='C) Whitelist / Blacklist Definitions (V1 Restricts) In "forward" mode: defined on queries In "reverse" mode: defined on database points',
        ),
    ] = None
    """
    C) Whitelist / Blacklist Definitions (V1 Restricts) In "forward" mode: defined on queries In "reverse" mode: defined on database points
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
