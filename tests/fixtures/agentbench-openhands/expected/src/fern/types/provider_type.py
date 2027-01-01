

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderType(enum.StrEnum):
    GITHUB = "github"
    GITLAB = "gitlab"
    BITBUCKET = "bitbucket"
    ENTERPRISE_SSO = "enterprise_sso"

    def visit(
        self,
        github: typing.Callable[[], T_Result],
        gitlab: typing.Callable[[], T_Result],
        bitbucket: typing.Callable[[], T_Result],
        enterprise_sso: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderType.GITHUB:
            return github()
        if self is ProviderType.GITLAB:
            return gitlab()
        if self is ProviderType.BITBUCKET:
            return bitbucket()
        if self is ProviderType.ENTERPRISE_SSO:
            return enterprise_sso()
