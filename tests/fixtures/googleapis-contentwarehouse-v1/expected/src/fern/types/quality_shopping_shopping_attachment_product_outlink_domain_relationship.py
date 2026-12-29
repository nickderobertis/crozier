

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityShoppingShoppingAttachmentProductOutlinkDomainRelationship(enum.StrEnum):
    """
    Whether an outlink points to the same domain or off-domain. Only added if the relationship is known, and the Offer has ref_type of OUTLINK.
    """

    OUTLINK_TARGET_RELATIONSHIP_UNKNOWN = "OUTLINK_TARGET_RELATIONSHIP_UNKNOWN"
    OUTLINK_TARGET_RELATIONSHIP_SAME_DOMAIN = "OUTLINK_TARGET_RELATIONSHIP_SAME_DOMAIN"
    OUTLINK_TARGET_RELATIONSHIP_OFF_DOMAIN = "OUTLINK_TARGET_RELATIONSHIP_OFF_DOMAIN"

    def visit(
        self,
        outlink_target_relationship_unknown: typing.Callable[[], T_Result],
        outlink_target_relationship_same_domain: typing.Callable[[], T_Result],
        outlink_target_relationship_off_domain: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is QualityShoppingShoppingAttachmentProductOutlinkDomainRelationship.OUTLINK_TARGET_RELATIONSHIP_UNKNOWN
        ):
            return outlink_target_relationship_unknown()
        if (
            self
            is QualityShoppingShoppingAttachmentProductOutlinkDomainRelationship.OUTLINK_TARGET_RELATIONSHIP_SAME_DOMAIN
        ):
            return outlink_target_relationship_same_domain()
        if (
            self
            is QualityShoppingShoppingAttachmentProductOutlinkDomainRelationship.OUTLINK_TARGET_RELATIONSHIP_OFF_DOMAIN
        ):
            return outlink_target_relationship_off_domain()
