

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LlamaGuardSettingsModel(enum.StrEnum):
    """
    The provider to use for evaluation. Only CloudFlare AI workers is supported for now.
    """

    CLOUDFLARE_THEBLOKE_LLAMAGUARD7B_AWQ = "cloudflare/thebloke/llamaguard-7b-awq"

    def visit(self, cloudflare_thebloke_llamaguard7b_awq: typing.Callable[[], T_Result]) -> T_Result:
        if self is LlamaGuardSettingsModel.CLOUDFLARE_THEBLOKE_LLAMAGUARD7B_AWQ:
            return cloudflare_thebloke_llamaguard7b_awq()
