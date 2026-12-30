

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CampaignType(enum.StrEnum):
    """
    Indicates the type of this campaign. Campaigns created or fetched via the API should currently all have a type of `personalization`, but if you get a campaign_id for an experiment and look it up, you may get an `other` value.
    """

    PERSONALIZATION = "personalization"
    OTHER = "other"

    def visit(self, personalization: typing.Callable[[], T_Result], other: typing.Callable[[], T_Result]) -> T_Result:
        if self is CampaignType.PERSONALIZATION:
            return personalization()
        if self is CampaignType.OTHER:
            return other()
