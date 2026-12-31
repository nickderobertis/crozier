

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReleaseWorkflowUploadFeedbackKind(enum.StrEnum):
    PLAYLIST_SELECTION = "playlistSelection"
    METADATA_SELECTION = "metadataSelection"
    RESCAN_CONFIRMATION = "rescanConfirmation"
    TRACKER_AUTHENTICATION = "trackerAuthentication"
    TWO_FACTOR = "twoFactor"
    TRACKER_INPUT = "trackerInput"
    QUESTIONNAIRE = "questionnaire"
    RULE_AUTHORIZATION = "ruleAuthorization"
    TRACKER_PREPARATION = "trackerPreparation"
    DUPLICATE_REVIEW = "duplicateReview"
    TRACKER_APPROVAL = "trackerApproval"
    UPLOAD_APPROVAL = "uploadApproval"
    REPREPARE = "reprepare"
    RECONCILIATION = "reconciliation"

    def visit(
        self,
        playlist_selection: typing.Callable[[], T_Result],
        metadata_selection: typing.Callable[[], T_Result],
        rescan_confirmation: typing.Callable[[], T_Result],
        tracker_authentication: typing.Callable[[], T_Result],
        two_factor: typing.Callable[[], T_Result],
        tracker_input: typing.Callable[[], T_Result],
        questionnaire: typing.Callable[[], T_Result],
        rule_authorization: typing.Callable[[], T_Result],
        tracker_preparation: typing.Callable[[], T_Result],
        duplicate_review: typing.Callable[[], T_Result],
        tracker_approval: typing.Callable[[], T_Result],
        upload_approval: typing.Callable[[], T_Result],
        reprepare: typing.Callable[[], T_Result],
        reconciliation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReleaseWorkflowUploadFeedbackKind.PLAYLIST_SELECTION:
            return playlist_selection()
        if self is ReleaseWorkflowUploadFeedbackKind.METADATA_SELECTION:
            return metadata_selection()
        if self is ReleaseWorkflowUploadFeedbackKind.RESCAN_CONFIRMATION:
            return rescan_confirmation()
        if self is ReleaseWorkflowUploadFeedbackKind.TRACKER_AUTHENTICATION:
            return tracker_authentication()
        if self is ReleaseWorkflowUploadFeedbackKind.TWO_FACTOR:
            return two_factor()
        if self is ReleaseWorkflowUploadFeedbackKind.TRACKER_INPUT:
            return tracker_input()
        if self is ReleaseWorkflowUploadFeedbackKind.QUESTIONNAIRE:
            return questionnaire()
        if self is ReleaseWorkflowUploadFeedbackKind.RULE_AUTHORIZATION:
            return rule_authorization()
        if self is ReleaseWorkflowUploadFeedbackKind.TRACKER_PREPARATION:
            return tracker_preparation()
        if self is ReleaseWorkflowUploadFeedbackKind.DUPLICATE_REVIEW:
            return duplicate_review()
        if self is ReleaseWorkflowUploadFeedbackKind.TRACKER_APPROVAL:
            return tracker_approval()
        if self is ReleaseWorkflowUploadFeedbackKind.UPLOAD_APPROVAL:
            return upload_approval()
        if self is ReleaseWorkflowUploadFeedbackKind.REPREPARE:
            return reprepare()
        if self is ReleaseWorkflowUploadFeedbackKind.RECONCILIATION:
            return reconciliation()
