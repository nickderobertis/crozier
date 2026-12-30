

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoAssetsVenomTransitionObjective(enum.StrEnum):
    """
    The objective this transition is about. REQUIRED.
    """

    OBJECTIVE_UNKNOWN = "OBJECTIVE_UNKNOWN"
    OBJECTIVE_INGREDIENT_DO_ALL = "OBJECTIVE_INGREDIENT_DO_ALL"
    OBJECTIVE_INGREDIENT_GO_LIVE = "OBJECTIVE_INGREDIENT_GO_LIVE"
    OBJECTIVE_INGREDIENT_VALIDATED = "OBJECTIVE_INGREDIENT_VALIDATED"
    OBJECTIVE_PRIMARY_ASSETS_DONE = "OBJECTIVE_PRIMARY_ASSETS_DONE"
    OBJECTIVE_PRIMARY_TRANSCODES_DONE = "OBJECTIVE_PRIMARY_TRANSCODES_DONE"
    OBJECTIVE_PREVIEW_DONE = "OBJECTIVE_PREVIEW_DONE"
    OBJECTIVE_TRANSMUXED_DONE = "OBJECTIVE_TRANSMUXED_DONE"
    OBJECTIVE_MEDIA_INFO_DONE = "OBJECTIVE_MEDIA_INFO_DONE"
    OBJECTIVE_PRIMARY720P_TRANSCODES_DONE = "OBJECTIVE_PRIMARY_720P_TRANSCODES_DONE"
    OBJECTIVE_PRIMARY1080P_TRANSCODES_DONE = "OBJECTIVE_PRIMARY_1080P_TRANSCODES_DONE"
    OBJECTIVE_PRIMARY2K_TRANSCODES_DONE = "OBJECTIVE_PRIMARY_2K_TRANSCODES_DONE"
    OBJECTIVE_PRIMARY4K_TRANSCODES_DONE = "OBJECTIVE_PRIMARY_4K_TRANSCODES_DONE"
    OBJECTIVE_PRIMARY8K_TRANSCODES_DONE = "OBJECTIVE_PRIMARY_8K_TRANSCODES_DONE"
    OBJECTIVE_FINGERPRINTS_DONE = "OBJECTIVE_FINGERPRINTS_DONE"
    OBJECTIVE_CHECKSUMS_DONE = "OBJECTIVE_CHECKSUMS_DONE"
    OBJECTIVE_CLAIM_DONE = "OBJECTIVE_CLAIM_DONE"
    OBJECTIVE_THUMBNAILS_DONE = "OBJECTIVE_THUMBNAILS_DONE"
    OBJECTIVE_LIVE_STITCHABLE_ASSETS_DONE = "OBJECTIVE_LIVE_STITCHABLE_ASSETS_DONE"
    OBJECTIVE_CRAWL_ASSETS_DONE = "OBJECTIVE_CRAWL_ASSETS_DONE"
    OBJECTIVE_VITAL_ASSETS_DONE = "OBJECTIVE_VITAL_ASSETS_DONE"
    OBJECTIVE_SAM_FEATURES_DONE = "OBJECTIVE_SAM_FEATURES_DONE"
    OBJECTIVE_SPEECH_RECOGNITION_DONE = "OBJECTIVE_SPEECH_RECOGNITION_DONE"
    OBJECTIVE_MULTI_TRACK_AUDIO_DONE = "OBJECTIVE_MULTI_TRACK_AUDIO_DONE"
    OBJECTIVE_SHORTS_READY = "OBJECTIVE_SHORTS_READY"
    OBJECTIVE720P_TRANSCODES_ONLY_DONE = "OBJECTIVE_720P_TRANSCODES_ONLY_DONE"

    def visit(
        self,
        objective_unknown: typing.Callable[[], T_Result],
        objective_ingredient_do_all: typing.Callable[[], T_Result],
        objective_ingredient_go_live: typing.Callable[[], T_Result],
        objective_ingredient_validated: typing.Callable[[], T_Result],
        objective_primary_assets_done: typing.Callable[[], T_Result],
        objective_primary_transcodes_done: typing.Callable[[], T_Result],
        objective_preview_done: typing.Callable[[], T_Result],
        objective_transmuxed_done: typing.Callable[[], T_Result],
        objective_media_info_done: typing.Callable[[], T_Result],
        objective_primary720p_transcodes_done: typing.Callable[[], T_Result],
        objective_primary1080p_transcodes_done: typing.Callable[[], T_Result],
        objective_primary2k_transcodes_done: typing.Callable[[], T_Result],
        objective_primary4k_transcodes_done: typing.Callable[[], T_Result],
        objective_primary8k_transcodes_done: typing.Callable[[], T_Result],
        objective_fingerprints_done: typing.Callable[[], T_Result],
        objective_checksums_done: typing.Callable[[], T_Result],
        objective_claim_done: typing.Callable[[], T_Result],
        objective_thumbnails_done: typing.Callable[[], T_Result],
        objective_live_stitchable_assets_done: typing.Callable[[], T_Result],
        objective_crawl_assets_done: typing.Callable[[], T_Result],
        objective_vital_assets_done: typing.Callable[[], T_Result],
        objective_sam_features_done: typing.Callable[[], T_Result],
        objective_speech_recognition_done: typing.Callable[[], T_Result],
        objective_multi_track_audio_done: typing.Callable[[], T_Result],
        objective_shorts_ready: typing.Callable[[], T_Result],
        objective720p_transcodes_only_done: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_UNKNOWN:
            return objective_unknown()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_INGREDIENT_DO_ALL:
            return objective_ingredient_do_all()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_INGREDIENT_GO_LIVE:
            return objective_ingredient_go_live()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_INGREDIENT_VALIDATED:
            return objective_ingredient_validated()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_PRIMARY_ASSETS_DONE:
            return objective_primary_assets_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_PRIMARY_TRANSCODES_DONE:
            return objective_primary_transcodes_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_PREVIEW_DONE:
            return objective_preview_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_TRANSMUXED_DONE:
            return objective_transmuxed_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_MEDIA_INFO_DONE:
            return objective_media_info_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_PRIMARY720P_TRANSCODES_DONE:
            return objective_primary720p_transcodes_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_PRIMARY1080P_TRANSCODES_DONE:
            return objective_primary1080p_transcodes_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_PRIMARY2K_TRANSCODES_DONE:
            return objective_primary2k_transcodes_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_PRIMARY4K_TRANSCODES_DONE:
            return objective_primary4k_transcodes_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_PRIMARY8K_TRANSCODES_DONE:
            return objective_primary8k_transcodes_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_FINGERPRINTS_DONE:
            return objective_fingerprints_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_CHECKSUMS_DONE:
            return objective_checksums_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_CLAIM_DONE:
            return objective_claim_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_THUMBNAILS_DONE:
            return objective_thumbnails_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_LIVE_STITCHABLE_ASSETS_DONE:
            return objective_live_stitchable_assets_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_CRAWL_ASSETS_DONE:
            return objective_crawl_assets_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_VITAL_ASSETS_DONE:
            return objective_vital_assets_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_SAM_FEATURES_DONE:
            return objective_sam_features_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_SPEECH_RECOGNITION_DONE:
            return objective_speech_recognition_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_MULTI_TRACK_AUDIO_DONE:
            return objective_multi_track_audio_done()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE_SHORTS_READY:
            return objective_shorts_ready()
        if self is VideoAssetsVenomTransitionObjective.OBJECTIVE720P_TRANSCODES_ONLY_DONE:
            return objective720p_transcodes_only_done()
