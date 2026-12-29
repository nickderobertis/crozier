

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoSearchProfileStateType(enum.StrEnum):
    """
    State that the UserProfile was changed to.
    """

    UNKNOWN_PROFILE_STATE = "UNKNOWN_PROFILE_STATE"
    STATE_DRAFT = "STATE_DRAFT"
    STATE_FAILED_PHONE_VERIFICATION = "STATE_FAILED_PHONE_VERIFICATION"
    STATE_FAILED_ID_VERIFICATION = "STATE_FAILED_ID_VERIFICATION"
    STATE_FAILED_CONTENT_VERIFICATION = "STATE_FAILED_CONTENT_VERIFICATION"
    STATE_NEEDS_MANUAL_REVIEW = "STATE_NEEDS_MANUAL_REVIEW"
    STATE_PUBLIC = "STATE_PUBLIC"
    STATE_DELETED = "STATE_DELETED"
    STATE_CONTENT_VERIFICATION_REQUIRED = "STATE_CONTENT_VERIFICATION_REQUIRED"
    STATE_REJECTED_FOR_IMPERSONATION = "STATE_REJECTED_FOR_IMPERSONATION"
    STATE_REQUIRES_ID_VERIFICATION = "STATE_REQUIRES_ID_VERIFICATION"

    def visit(
        self,
        unknown_profile_state: typing.Callable[[], T_Result],
        state_draft: typing.Callable[[], T_Result],
        state_failed_phone_verification: typing.Callable[[], T_Result],
        state_failed_id_verification: typing.Callable[[], T_Result],
        state_failed_content_verification: typing.Callable[[], T_Result],
        state_needs_manual_review: typing.Callable[[], T_Result],
        state_public: typing.Callable[[], T_Result],
        state_deleted: typing.Callable[[], T_Result],
        state_content_verification_required: typing.Callable[[], T_Result],
        state_rejected_for_impersonation: typing.Callable[[], T_Result],
        state_requires_id_verification: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoSearchProfileStateType.UNKNOWN_PROFILE_STATE:
            return unknown_profile_state()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_DRAFT:
            return state_draft()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_FAILED_PHONE_VERIFICATION:
            return state_failed_phone_verification()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_FAILED_ID_VERIFICATION:
            return state_failed_id_verification()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_FAILED_CONTENT_VERIFICATION:
            return state_failed_content_verification()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_NEEDS_MANUAL_REVIEW:
            return state_needs_manual_review()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_PUBLIC:
            return state_public()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_DELETED:
            return state_deleted()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_CONTENT_VERIFICATION_REQUIRED:
            return state_content_verification_required()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_REJECTED_FOR_IMPERSONATION:
            return state_rejected_for_impersonation()
        if self is SocialGraphApiProtoSearchProfileStateType.STATE_REQUIRES_ID_VERIFICATION:
            return state_requires_id_verification()
