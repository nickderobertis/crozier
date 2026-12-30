

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoThumbnailsThumbnailScoreModelVersion(enum.StrEnum):
    MODEL_VERSION_UNKNOWN = "MODEL_VERSION_UNKNOWN"
    MODEL_VERSION_ONE = "MODEL_VERSION_ONE"
    MODEL_VERSION_TWO = "MODEL_VERSION_TWO"
    MODEL_VERSION_THREE = "MODEL_VERSION_THREE"
    MODEL_VERSION_FOUR = "MODEL_VERSION_FOUR"
    MODEL_RACY_WATCHPAGE20180115 = "MODEL_RACY_WATCHPAGE_2018_01_15"
    MODEL_RACY_WATCHPAGE20200420 = "MODEL_RACY_WATCHPAGE_2020_04_20"
    MODEL_RACY_WATCHPAGE20200420A = "MODEL_RACY_WATCHPAGE_2020_04_20A"
    MODEL_RACY_WATCHPAGE20200420FLAGGED = "MODEL_RACY_WATCHPAGE_2020_04_20_FLAGGED"
    MODEL_RACY_WATCHPAGE20210504 = "MODEL_RACY_WATCHPAGE_2021_05_04"
    MODEL_RACY_WATCHPAGE20210504FLAGGED = "MODEL_RACY_WATCHPAGE_2021_05_04_FLAGGED"
    MODEL_RACY_WATCHPAGE20210504FLAGGED_SHORTS = "MODEL_RACY_WATCHPAGE_2021_05_04_FLAGGED_SHORTS"
    MODEL_RACY_WATCHPAGE20210504FLAGGED_HOME = "MODEL_RACY_WATCHPAGE_2021_05_04_FLAGGED_HOME"
    MODEL_RACY_WATCHPAGE20210504FLAGGED_WATCHNEXT = "MODEL_RACY_WATCHPAGE_2021_05_04_FLAGGED_WATCHNEXT"
    MODEL_RACY_WATCHPAGE_V4 = "MODEL_RACY_WATCHPAGE_V4"
    MODEL_RACY_WATCHPAGE_V5 = "MODEL_RACY_WATCHPAGE_V5"
    MODEL_RACY_WATCHPAGE_V5FLAGGED = "MODEL_RACY_WATCHPAGE_V5_FLAGGED"
    MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_V1 = "MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_V1"
    MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_WF_V1 = "MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_WF_V1"
    MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_V1FLAGGED = "MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_V1_FLAGGED"
    MODEL_RACY_WATCHPAGE_RELEASE = "MODEL_RACY_WATCHPAGE_RELEASE"
    MODEL_RACY_SHORTS_WATCHPAGE_V1 = "MODEL_RACY_SHORTS_WATCHPAGE_V1"
    MODEL_RACY_SHORTS_WATCHPAGE_V1FLAGGED = "MODEL_RACY_SHORTS_WATCHPAGE_V1_FLAGGED"
    MODEL_RACY_SHORTS_WATCHPAGE_V2 = "MODEL_RACY_SHORTS_WATCHPAGE_V2"
    MODEL_RACY_SHORTS_WATCHPAGE_V2FLAGGED = "MODEL_RACY_SHORTS_WATCHPAGE_V2_FLAGGED"
    MODEL_RACY_SHORTS_WATCHPAGE_V3 = "MODEL_RACY_SHORTS_WATCHPAGE_V3"
    MODEL_RACY_SHORTS_WATCHPAGE_NF_V3 = "MODEL_RACY_SHORTS_WATCHPAGE_NF_V3"
    MODEL_RACY_SHORTS_WATCHPAGE_WF_V3 = "MODEL_RACY_SHORTS_WATCHPAGE_WF_V3"
    MODEL_RACY_SHORTS_WATCHPAGE_V3FLAGGED = "MODEL_RACY_SHORTS_WATCHPAGE_V3_FLAGGED"
    MODEL_RACY_SHORTS_WATCHPAGE_NF_V3FLAGGED = "MODEL_RACY_SHORTS_WATCHPAGE_NF_V3_FLAGGED"
    MODEL_RACY_SHORTS_WATCHPAGE_WF_V3FLAGGED = "MODEL_RACY_SHORTS_WATCHPAGE_WF_V3_FLAGGED"
    MODEL_RACY_SHORTS_WATCHPAGE_RELEASE = "MODEL_RACY_SHORTS_WATCHPAGE_RELEASE"
    MODEL_RACY_THUMB20190402 = "MODEL_RACY_THUMB_2019_04_02"
    MODEL_RACY_THUMB20190812 = "MODEL_RACY_THUMB_2019_08_12"
    MODEL_RACY_THUMB20190812A = "MODEL_RACY_THUMB_2019_08_12A"
    MODEL_RACY_THUMB20190812B = "MODEL_RACY_THUMB_2019_08_12B"
    MODEL_RACY_THUMB20190812C = "MODEL_RACY_THUMB_2019_08_12C"
    MODEL_RACY_THUMB20190812D = "MODEL_RACY_THUMB_2019_08_12D"
    MODEL_RACY_THUMB20190812E = "MODEL_RACY_THUMB_2019_08_12E"
    MODEL_RACY_THUMB20190812CALIBRATED = "MODEL_RACY_THUMB_2019_08_12_CALIBRATED"
    MODEL_RACY_THUMB20190812FLAGGED = "MODEL_RACY_THUMB_2019_08_12_FLAGGED"
    MODEL_RACY_THUMB_RELEASE = "MODEL_RACY_THUMB_RELEASE"
    MODEL_QUALITY20190924 = "MODEL_QUALITY_2019_09_24"
    MODEL_QUALITY20191111 = "MODEL_QUALITY_2019_11_11"
    MODEL_QUALITY20201112 = "MODEL_QUALITY_2020_11_12"
    MODEL_RACY_THUMB201908124A = "MODEL_RACY_THUMB_2019_08_12_4A"
    MODEL_RACY_THUMB201908124B = "MODEL_RACY_THUMB_2019_08_12_4B"
    MODEL_RACY_THUMB201908124C = "MODEL_RACY_THUMB_2019_08_12_4C"
    MODEL_RACY_THUMB20190812UPDATEDSS = "MODEL_RACY_THUMB_2019_08_12_UPDATEDSS"
    MODEL_RACY_THUMB20190402ABLATE_ALL = "MODEL_RACY_THUMB_2019_04_02_ABLATE_ALL"
    MODEL_RACY_THUMB20190402ABLATE_V3 = "MODEL_RACY_THUMB_2019_04_02_ABLATE_V3"
    MODEL_RACY_THUMB20190812ABLATE_HUMAN_RATING = "MODEL_RACY_THUMB_2019_08_12_ABLATE_HUMAN_RATING"
    MODEL_RACY_THUMB20190812ABLATE_USER_FLAGGING = "MODEL_RACY_THUMB_2019_08_12_ABLATE_USER_FLAGGING"
    MODEL_RACY_THUMB20200224 = "MODEL_RACY_THUMB_2020_02_24"
    MODEL_RACY_THUMB20200224CALIBRATED = "MODEL_RACY_THUMB_2020_02_24_CALIBRATED"
    MODEL_RACY_THUMB20200224FLAGGED = "MODEL_RACY_THUMB_2020_02_24_FLAGGED"
    MODEL_RACY_THUMB20200224EFF = "MODEL_RACY_THUMB_2020_02_24_EFF"
    MODEL_RACY_THUMB_V5 = "MODEL_RACY_THUMB_V5"
    MODEL_THUMB_EMBEDDING20201201 = "MODEL_THUMB_EMBEDDING_20201201"
    MODEL_PQC202108160 = "MODEL_PQC_20210816_0"
    MODEL_VERSION_TEST = "MODEL_VERSION_TEST"

    def visit(
        self,
        model_version_unknown: typing.Callable[[], T_Result],
        model_version_one: typing.Callable[[], T_Result],
        model_version_two: typing.Callable[[], T_Result],
        model_version_three: typing.Callable[[], T_Result],
        model_version_four: typing.Callable[[], T_Result],
        model_racy_watchpage20180115: typing.Callable[[], T_Result],
        model_racy_watchpage20200420: typing.Callable[[], T_Result],
        model_racy_watchpage20200420a: typing.Callable[[], T_Result],
        model_racy_watchpage20200420flagged: typing.Callable[[], T_Result],
        model_racy_watchpage20210504: typing.Callable[[], T_Result],
        model_racy_watchpage20210504flagged: typing.Callable[[], T_Result],
        model_racy_watchpage20210504flagged_shorts: typing.Callable[[], T_Result],
        model_racy_watchpage20210504flagged_home: typing.Callable[[], T_Result],
        model_racy_watchpage20210504flagged_watchnext: typing.Callable[[], T_Result],
        model_racy_watchpage_v4: typing.Callable[[], T_Result],
        model_racy_watchpage_v5: typing.Callable[[], T_Result],
        model_racy_watchpage_v5flagged: typing.Callable[[], T_Result],
        model_racy_watchpage_immersive_live_v1: typing.Callable[[], T_Result],
        model_racy_watchpage_immersive_live_wf_v1: typing.Callable[[], T_Result],
        model_racy_watchpage_immersive_live_v1flagged: typing.Callable[[], T_Result],
        model_racy_watchpage_release: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_v1: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_v1flagged: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_v2: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_v2flagged: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_v3: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_nf_v3: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_wf_v3: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_v3flagged: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_nf_v3flagged: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_wf_v3flagged: typing.Callable[[], T_Result],
        model_racy_shorts_watchpage_release: typing.Callable[[], T_Result],
        model_racy_thumb20190402: typing.Callable[[], T_Result],
        model_racy_thumb20190812: typing.Callable[[], T_Result],
        model_racy_thumb20190812a: typing.Callable[[], T_Result],
        model_racy_thumb20190812b: typing.Callable[[], T_Result],
        model_racy_thumb20190812c: typing.Callable[[], T_Result],
        model_racy_thumb20190812d: typing.Callable[[], T_Result],
        model_racy_thumb20190812e: typing.Callable[[], T_Result],
        model_racy_thumb20190812calibrated: typing.Callable[[], T_Result],
        model_racy_thumb20190812flagged: typing.Callable[[], T_Result],
        model_racy_thumb_release: typing.Callable[[], T_Result],
        model_quality20190924: typing.Callable[[], T_Result],
        model_quality20191111: typing.Callable[[], T_Result],
        model_quality20201112: typing.Callable[[], T_Result],
        model_racy_thumb201908124a: typing.Callable[[], T_Result],
        model_racy_thumb201908124b: typing.Callable[[], T_Result],
        model_racy_thumb201908124c: typing.Callable[[], T_Result],
        model_racy_thumb20190812updatedss: typing.Callable[[], T_Result],
        model_racy_thumb20190402ablate_all: typing.Callable[[], T_Result],
        model_racy_thumb20190402ablate_v3: typing.Callable[[], T_Result],
        model_racy_thumb20190812ablate_human_rating: typing.Callable[[], T_Result],
        model_racy_thumb20190812ablate_user_flagging: typing.Callable[[], T_Result],
        model_racy_thumb20200224: typing.Callable[[], T_Result],
        model_racy_thumb20200224calibrated: typing.Callable[[], T_Result],
        model_racy_thumb20200224flagged: typing.Callable[[], T_Result],
        model_racy_thumb20200224eff: typing.Callable[[], T_Result],
        model_racy_thumb_v5: typing.Callable[[], T_Result],
        model_thumb_embedding20201201: typing.Callable[[], T_Result],
        model_pqc202108160: typing.Callable[[], T_Result],
        model_version_test: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_VERSION_UNKNOWN:
            return model_version_unknown()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_VERSION_ONE:
            return model_version_one()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_VERSION_TWO:
            return model_version_two()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_VERSION_THREE:
            return model_version_three()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_VERSION_FOUR:
            return model_version_four()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20180115:
            return model_racy_watchpage20180115()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20200420:
            return model_racy_watchpage20200420()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20200420A:
            return model_racy_watchpage20200420a()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20200420FLAGGED:
            return model_racy_watchpage20200420flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20210504:
            return model_racy_watchpage20210504()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20210504FLAGGED:
            return model_racy_watchpage20210504flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20210504FLAGGED_SHORTS:
            return model_racy_watchpage20210504flagged_shorts()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20210504FLAGGED_HOME:
            return model_racy_watchpage20210504flagged_home()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE20210504FLAGGED_WATCHNEXT:
            return model_racy_watchpage20210504flagged_watchnext()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE_V4:
            return model_racy_watchpage_v4()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE_V5:
            return model_racy_watchpage_v5()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE_V5FLAGGED:
            return model_racy_watchpage_v5flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_V1:
            return model_racy_watchpage_immersive_live_v1()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_WF_V1:
            return model_racy_watchpage_immersive_live_wf_v1()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE_IMMERSIVE_LIVE_V1FLAGGED:
            return model_racy_watchpage_immersive_live_v1flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_WATCHPAGE_RELEASE:
            return model_racy_watchpage_release()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_V1:
            return model_racy_shorts_watchpage_v1()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_V1FLAGGED:
            return model_racy_shorts_watchpage_v1flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_V2:
            return model_racy_shorts_watchpage_v2()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_V2FLAGGED:
            return model_racy_shorts_watchpage_v2flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_V3:
            return model_racy_shorts_watchpage_v3()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_NF_V3:
            return model_racy_shorts_watchpage_nf_v3()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_WF_V3:
            return model_racy_shorts_watchpage_wf_v3()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_V3FLAGGED:
            return model_racy_shorts_watchpage_v3flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_NF_V3FLAGGED:
            return model_racy_shorts_watchpage_nf_v3flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_WF_V3FLAGGED:
            return model_racy_shorts_watchpage_wf_v3flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_SHORTS_WATCHPAGE_RELEASE:
            return model_racy_shorts_watchpage_release()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190402:
            return model_racy_thumb20190402()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812:
            return model_racy_thumb20190812()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812A:
            return model_racy_thumb20190812a()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812B:
            return model_racy_thumb20190812b()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812C:
            return model_racy_thumb20190812c()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812D:
            return model_racy_thumb20190812d()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812E:
            return model_racy_thumb20190812e()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812CALIBRATED:
            return model_racy_thumb20190812calibrated()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812FLAGGED:
            return model_racy_thumb20190812flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB_RELEASE:
            return model_racy_thumb_release()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_QUALITY20190924:
            return model_quality20190924()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_QUALITY20191111:
            return model_quality20191111()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_QUALITY20201112:
            return model_quality20201112()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB201908124A:
            return model_racy_thumb201908124a()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB201908124B:
            return model_racy_thumb201908124b()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB201908124C:
            return model_racy_thumb201908124c()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812UPDATEDSS:
            return model_racy_thumb20190812updatedss()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190402ABLATE_ALL:
            return model_racy_thumb20190402ablate_all()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190402ABLATE_V3:
            return model_racy_thumb20190402ablate_v3()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812ABLATE_HUMAN_RATING:
            return model_racy_thumb20190812ablate_human_rating()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20190812ABLATE_USER_FLAGGING:
            return model_racy_thumb20190812ablate_user_flagging()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20200224:
            return model_racy_thumb20200224()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20200224CALIBRATED:
            return model_racy_thumb20200224calibrated()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20200224FLAGGED:
            return model_racy_thumb20200224flagged()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB20200224EFF:
            return model_racy_thumb20200224eff()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_RACY_THUMB_V5:
            return model_racy_thumb_v5()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_THUMB_EMBEDDING20201201:
            return model_thumb_embedding20201201()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_PQC202108160:
            return model_pqc202108160()
        if self is VideoThumbnailsThumbnailScoreModelVersion.MODEL_VERSION_TEST:
            return model_version_test()
