

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchDolphinScoringConfigInferenceMethod(enum.StrEnum):
    """
    The method to use for inference. This must be set or inference will fail.
    """

    NONE = "NONE"
    RPC = "RPC"
    IN_PROCESS = "IN_PROCESS"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        rpc: typing.Callable[[], T_Result],
        in_process: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchDolphinScoringConfigInferenceMethod.NONE:
            return none()
        if self is VideoContentSearchDolphinScoringConfigInferenceMethod.RPC:
            return rpc()
        if self is VideoContentSearchDolphinScoringConfigInferenceMethod.IN_PROCESS:
            return in_process()
