

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttentionalEntitiesMentionPropertiesSalience(enum.StrEnum):
    """
    How salient this mention is. This field will only be set if the mention is derived from a SearchAnswerValue. See go/webresultsdata-as-aes for more details.
    """

    UNKNOWN_SALIENCE = "UNKNOWN_SALIENCE"
    PRIMARY = "PRIMARY"
    METADATA = "METADATA"

    def visit(
        self,
        unknown_salience: typing.Callable[[], T_Result],
        primary: typing.Callable[[], T_Result],
        metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttentionalEntitiesMentionPropertiesSalience.UNKNOWN_SALIENCE:
            return unknown_salience()
        if self is AttentionalEntitiesMentionPropertiesSalience.PRIMARY:
            return primary()
        if self is AttentionalEntitiesMentionPropertiesSalience.METADATA:
            return metadata()
