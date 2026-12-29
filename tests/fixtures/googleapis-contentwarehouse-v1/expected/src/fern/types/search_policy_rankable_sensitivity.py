

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_qrewrite_account_provenance import QualityQrewriteAccountProvenance
from .search_policy_rankable_sensitivity_attentional_entity import SearchPolicyRankableSensitivityAttentionalEntity
from .search_policy_rankable_sensitivity_follow_on import SearchPolicyRankableSensitivityFollowOn
from .search_policy_rankable_sensitivity_fulfillment import SearchPolicyRankableSensitivityFulfillment
from .search_policy_rankable_sensitivity_grounding_provider import SearchPolicyRankableSensitivityGroundingProvider
from .search_policy_rankable_sensitivity_prefilter import SearchPolicyRankableSensitivityPrefilter
from .search_policy_rankable_sensitivity_query_understanding import SearchPolicyRankableSensitivityQueryUnderstanding
from .search_policy_rankable_sensitivity_sensitivity_mode import SearchPolicyRankableSensitivitySensitivityMode
from .search_policy_rankable_sensitivity_synthetic_intent import SearchPolicyRankableSensitivitySyntheticIntent


class SearchPolicyRankableSensitivity(UniversalBaseModel):
    """
    Encapsulates sensitivity mode, source, and other metadata, used for ranking when there are multiple sensitivies set by default sources (eg, followon, query understanding, attentional entity).
    """

    account_provenance: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityQrewriteAccountProvenance]],
        FieldMetadata(alias="accountProvenance"),
        pydantic.Field(
            alias="accountProvenance",
            description="Propagated from knowledge.answers.sensitivity.Sensitivity account_provenance. Any ambiguity between the data here and dasher_user should be resolved by the conversion to pToken in http://source/search?q=symbol:CreatePTokenFromSensitivity",
        ),
    ] = None
    """
    Propagated from knowledge.answers.sensitivity.Sensitivity account_provenance. Any ambiguity between the data here and dasher_user should be resolved by the conversion to pToken in http://source/search?q=symbol:CreatePTokenFromSensitivity
    """

    attentional_entity: typing_extensions.Annotated[
        typing.Optional[SearchPolicyRankableSensitivityAttentionalEntity],
        FieldMetadata(alias="attentionalEntity"),
        pydantic.Field(alias="attentionalEntity"),
    ] = None
    dasher_user: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="dasherUser"),
        pydantic.Field(alias="dasherUser", description="True iff the query is from a Dasher user."),
    ] = None
    """
    True iff the query is from a Dasher user.
    """

    followon: typing.Optional[SearchPolicyRankableSensitivityFollowOn] = None
    grounding_provider: typing_extensions.Annotated[
        typing.Optional[SearchPolicyRankableSensitivityGroundingProvider],
        FieldMetadata(alias="groundingProvider"),
        pydantic.Field(alias="groundingProvider"),
    ] = None
    prefilter: typing.Optional[SearchPolicyRankableSensitivityPrefilter] = None
    qu: typing.Optional[SearchPolicyRankableSensitivityQueryUnderstanding] = None
    sensitivity_mode: typing_extensions.Annotated[
        typing.Optional[SearchPolicyRankableSensitivitySensitivityMode],
        FieldMetadata(alias="sensitivityMode"),
        pydantic.Field(alias="sensitivityMode", description="Key of a sensitivity."),
    ] = None
    """
    Key of a sensitivity.
    """

    synthetic_intent: typing_extensions.Annotated[
        typing.Optional[SearchPolicyRankableSensitivitySyntheticIntent],
        FieldMetadata(alias="syntheticIntent"),
        pydantic.Field(alias="syntheticIntent"),
    ] = None
    winning_fulfillment: typing_extensions.Annotated[
        typing.Optional[SearchPolicyRankableSensitivityFulfillment],
        FieldMetadata(alias="winningFulfillment"),
        pydantic.Field(alias="winningFulfillment"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
