

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoVideoStreamInfoAudioStreamProfile(enum.StrEnum):
    PROFILE_UNKNOWN = "PROFILE_UNKNOWN"
    PROFILE_AAC_MAIN = "PROFILE_AAC_MAIN"
    PROFILE_AAC_LOW = "PROFILE_AAC_LOW"
    PROFILE_AAC_SSR = "PROFILE_AAC_SSR"
    PROFILE_AAC_LTP = "PROFILE_AAC_LTP"
    PROFILE_AAC_HE = "PROFILE_AAC_HE"
    PROFILE_AAC_HE_V2 = "PROFILE_AAC_HE_V2"
    PROFILE_AAC_LD = "PROFILE_AAC_LD"
    PROFILE_AAC_ELD = "PROFILE_AAC_ELD"
    PROFILE_AVC_CONSTRAINED = "PROFILE_AVC_CONSTRAINED"
    PROFILE_AVC_INTRA = "PROFILE_AVC_INTRA"
    PROFILE_AVC_BASELINE = "PROFILE_AVC_BASELINE"
    PROFILE_AVC_CONSTRAINED_BASELINE = "PROFILE_AVC_CONSTRAINED_BASELINE"
    PROFILE_AVC_MAIN = "PROFILE_AVC_MAIN"
    PROFILE_AVC_EXTENDED = "PROFILE_AVC_EXTENDED"
    PROFILE_AVC_HIGH = "PROFILE_AVC_HIGH"
    PROFILE_AVC_HIGH10 = "PROFILE_AVC_HIGH10"
    PROFILE_AVC_HIGH10INTRA = "PROFILE_AVC_HIGH10_INTRA"
    PROFILE_AVC_HIGH422 = "PROFILE_AVC_HIGH422"
    PROFILE_AVC_HIGH422INTRA = "PROFILE_AVC_HIGH422_INTRA"
    PROFILE_AVC_HIGH444 = "PROFILE_AVC_HIGH444"
    PROFILE_HIGH444PREDICTIVE = "PROFILE_HIGH444_PREDICTIVE"
    PROFILE_AVC_HIGH444INTRA = "PROFILE_AVC_HIGH444_INTRA"
    PROFILE_AVC_CAVLC444 = "PROFILE_AVC_CAVLC444"
    PROFILE_VP90 = "PROFILE_VP9_0"
    PROFILE_VP91 = "PROFILE_VP9_1"
    PROFILE_VP92 = "PROFILE_VP9_2"
    PROFILE_VP93 = "PROFILE_VP9_3"
    PROFILE_HEVC_MAIN = "PROFILE_HEVC_MAIN"
    PROFILE_HEVC_MAIN10 = "PROFILE_HEVC_MAIN_10"
    PROFILE_HEVC_MAIN_STILL_PICTURE = "PROFILE_HEVC_MAIN_STILL_PICTURE"
    PROFILE_HEVC_REXT = "PROFILE_HEVC_REXT"
    PROFILE_DOVI5 = "PROFILE_DOVI_5"

    def visit(
        self,
        profile_unknown: typing.Callable[[], T_Result],
        profile_aac_main: typing.Callable[[], T_Result],
        profile_aac_low: typing.Callable[[], T_Result],
        profile_aac_ssr: typing.Callable[[], T_Result],
        profile_aac_ltp: typing.Callable[[], T_Result],
        profile_aac_he: typing.Callable[[], T_Result],
        profile_aac_he_v2: typing.Callable[[], T_Result],
        profile_aac_ld: typing.Callable[[], T_Result],
        profile_aac_eld: typing.Callable[[], T_Result],
        profile_avc_constrained: typing.Callable[[], T_Result],
        profile_avc_intra: typing.Callable[[], T_Result],
        profile_avc_baseline: typing.Callable[[], T_Result],
        profile_avc_constrained_baseline: typing.Callable[[], T_Result],
        profile_avc_main: typing.Callable[[], T_Result],
        profile_avc_extended: typing.Callable[[], T_Result],
        profile_avc_high: typing.Callable[[], T_Result],
        profile_avc_high10: typing.Callable[[], T_Result],
        profile_avc_high10intra: typing.Callable[[], T_Result],
        profile_avc_high422: typing.Callable[[], T_Result],
        profile_avc_high422intra: typing.Callable[[], T_Result],
        profile_avc_high444: typing.Callable[[], T_Result],
        profile_high444predictive: typing.Callable[[], T_Result],
        profile_avc_high444intra: typing.Callable[[], T_Result],
        profile_avc_cavlc444: typing.Callable[[], T_Result],
        profile_vp90: typing.Callable[[], T_Result],
        profile_vp91: typing.Callable[[], T_Result],
        profile_vp92: typing.Callable[[], T_Result],
        profile_vp93: typing.Callable[[], T_Result],
        profile_hevc_main: typing.Callable[[], T_Result],
        profile_hevc_main10: typing.Callable[[], T_Result],
        profile_hevc_main_still_picture: typing.Callable[[], T_Result],
        profile_hevc_rext: typing.Callable[[], T_Result],
        profile_dovi5: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_UNKNOWN:
            return profile_unknown()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AAC_MAIN:
            return profile_aac_main()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AAC_LOW:
            return profile_aac_low()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AAC_SSR:
            return profile_aac_ssr()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AAC_LTP:
            return profile_aac_ltp()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AAC_HE:
            return profile_aac_he()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AAC_HE_V2:
            return profile_aac_he_v2()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AAC_LD:
            return profile_aac_ld()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AAC_ELD:
            return profile_aac_eld()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_CONSTRAINED:
            return profile_avc_constrained()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_INTRA:
            return profile_avc_intra()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_BASELINE:
            return profile_avc_baseline()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_CONSTRAINED_BASELINE:
            return profile_avc_constrained_baseline()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_MAIN:
            return profile_avc_main()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_EXTENDED:
            return profile_avc_extended()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_HIGH:
            return profile_avc_high()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_HIGH10:
            return profile_avc_high10()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_HIGH10INTRA:
            return profile_avc_high10intra()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_HIGH422:
            return profile_avc_high422()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_HIGH422INTRA:
            return profile_avc_high422intra()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_HIGH444:
            return profile_avc_high444()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_HIGH444PREDICTIVE:
            return profile_high444predictive()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_HIGH444INTRA:
            return profile_avc_high444intra()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_AVC_CAVLC444:
            return profile_avc_cavlc444()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_VP90:
            return profile_vp90()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_VP91:
            return profile_vp91()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_VP92:
            return profile_vp92()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_VP93:
            return profile_vp93()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_HEVC_MAIN:
            return profile_hevc_main()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_HEVC_MAIN10:
            return profile_hevc_main10()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_HEVC_MAIN_STILL_PICTURE:
            return profile_hevc_main_still_picture()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_HEVC_REXT:
            return profile_hevc_rext()
        if self is VideoVideoStreamInfoAudioStreamProfile.PROFILE_DOVI5:
            return profile_dovi5()
