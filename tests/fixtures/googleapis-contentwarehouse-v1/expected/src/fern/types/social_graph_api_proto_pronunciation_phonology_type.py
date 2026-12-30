

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoPronunciationPhonologyType(enum.StrEnum):
    PHONOLOGY_TYPE_UNKNOWN = "PHONOLOGY_TYPE_UNKNOWN"
    PSAMPA = "PSAMPA"

    def visit(
        self, phonology_type_unknown: typing.Callable[[], T_Result], psampa: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SocialGraphApiProtoPronunciationPhonologyType.PHONOLOGY_TYPE_UNKNOWN:
            return phonology_type_unknown()
        if self is SocialGraphApiProtoPronunciationPhonologyType.PSAMPA:
            return psampa()
