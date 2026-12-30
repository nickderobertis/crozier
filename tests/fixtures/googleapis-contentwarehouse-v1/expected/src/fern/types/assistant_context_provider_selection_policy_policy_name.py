

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantContextProviderSelectionPolicyPolicyName(enum.StrEnum):
    """
    Name of the policy.
    """

    UNSET_POLICY = "UNSET_POLICY"
    QUERY_RESTRICTED_SPOTIFY_POLICY = "QUERY_RESTRICTED_SPOTIFY_POLICY"
    QUERY_RESTRICTED_PANDORA_POLICY = "QUERY_RESTRICTED_PANDORA_POLICY"
    QUERY_RESTRICTED_NETFLIX_POLICY = "QUERY_RESTRICTED_NETFLIX_POLICY"

    def visit(
        self,
        unset_policy: typing.Callable[[], T_Result],
        query_restricted_spotify_policy: typing.Callable[[], T_Result],
        query_restricted_pandora_policy: typing.Callable[[], T_Result],
        query_restricted_netflix_policy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantContextProviderSelectionPolicyPolicyName.UNSET_POLICY:
            return unset_policy()
        if self is AssistantContextProviderSelectionPolicyPolicyName.QUERY_RESTRICTED_SPOTIFY_POLICY:
            return query_restricted_spotify_policy()
        if self is AssistantContextProviderSelectionPolicyPolicyName.QUERY_RESTRICTED_PANDORA_POLICY:
            return query_restricted_pandora_policy()
        if self is AssistantContextProviderSelectionPolicyPolicyName.QUERY_RESTRICTED_NETFLIX_POLICY:
            return query_restricted_netflix_policy()
