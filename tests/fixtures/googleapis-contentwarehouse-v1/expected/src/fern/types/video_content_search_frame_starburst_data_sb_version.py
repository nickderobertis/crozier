

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContentSearchFrameStarburstDataSbVersion(enum.StrEnum):
    """
    Starburst version. Possible values are: STARBURST_TEXT_V4 STARBURST_TEXT_V4_5 STARBURST_TEXT_V4_PLC STARBURST_TEXT_V5
    """

    SIGNAL_VERSION_UNSPECIFIED = "SIGNAL_VERSION_UNSPECIFIED"
    RAID_V1 = "RAID_V1"
    RAID_V2 = "RAID_V2"
    RAID_V22 = "RAID_V2_2"
    RAID_V2NEST = "RAID_V2_NEST"
    RAID_V3 = "RAID_V3"
    RAID_FOREGROUND_SEGMENTER_V1 = "RAID_FOREGROUND_SEGMENTER_V1"
    RAID_FOREGROUND_SEGMENTER_V2 = "RAID_FOREGROUND_SEGMENTER_V2"
    RAID_PRODUCT_SEGMENTER_V1 = "RAID_PRODUCT_SEGMENTER_V1"
    RAID_PRODUCT_SEGMENTER_V2 = "RAID_PRODUCT_SEGMENTER_V2"
    BARCODE_V1 = "BARCODE_V1"
    BARCODE_V2 = "BARCODE_V2"
    BARCODE_V3 = "BARCODE_V3"
    LOGO_DEEPLOGO = "LOGO_DEEPLOGO"
    LOGO_V1 = "LOGO_V1"
    LOGO_V2 = "LOGO_V2"
    LOGO_V2PLUS = "LOGO_V2_PLUS"
    LOGO_MNET_V2 = "LOGO_MNET_V2"
    LOGO_MNET_V2HATE_SYMBOLS = "LOGO_MNET_V2_HATE_SYMBOLS"
    ICA_HNET = "ICA_HNET"
    ICA_INET = "ICA_INET"
    ICA_KNET = "ICA_KNET"
    ICA_LNET = "ICA_LNET"
    ICA_OIDV6GNET = "ICA_OIDV6_GNET"
    ICA_ONET = "ICA_ONET"
    ICA_PNET = "ICA_PNET"
    ICA_PNET_SENSITIVE = "ICA_PNET_SENSITIVE"
    ICA_RNET = "ICA_RNET"
    NIMA_VQ_V1 = "NIMA_VQ_V1"
    NIMA_AVA_V1 = "NIMA_AVA_V1"
    NIMA_VQ_V2 = "NIMA_VQ_V2"
    NIMA_AVA_V2 = "NIMA_AVA_V2"
    ATT_GMAIL = "ATT_GMAIL"
    ATT_MS = "ATT_MS"
    IM2SHOP_LOCAL_V1 = "IM2SHOP_LOCAL_V1"
    IM2SHOP_LOCAL_V2 = "IM2SHOP_LOCAL_V2"
    NIMBY_RAW_V0 = "NIMBY_RAW_V0"
    NIMBY_RAW_V1 = "NIMBY_RAW_V1"
    NIMBY_TOKENIZER_V0 = "NIMBY_TOKENIZER_V0"
    NIMBY_TOKENIZER_V1 = "NIMBY_TOKENIZER_V1"
    IM2QUERY_LABELED_PRODUCTS_V1 = "IM2QUERY_LABELED_PRODUCTS_V1"
    IM2QUERY_LABELED_PRODUCTS_V2 = "IM2QUERY_LABELED_PRODUCTS_V2"
    PLACE_EMB_V1 = "PLACE_EMB_V1"
    PLACE_EMB_V2 = "PLACE_EMB_V2"
    STARBURST_V3 = "STARBURST_V3"
    STARBURST_V4 = "STARBURST_V4"
    STARBURST_V401 = "STARBURST_V4_01"
    STARBURST_VISUAL_V4 = "STARBURST_VISUAL_V4"
    STARBURST_V5 = "STARBURST_V5"
    STARBURST_V55 = "STARBURST_V5_5"
    ATTRIBUTE_EMBEDDING_V1 = "ATTRIBUTE_EMBEDDING_V1"
    PHOTOCAT_V1 = "PHOTOCAT_V1"
    PHOTOCAT_V3 = "PHOTOCAT_V3"
    PHOTOCAT_V4 = "PHOTOCAT_V4"
    PHOTOCAT_V5 = "PHOTOCAT_V5"
    STARBURST_TEXT_V4 = "STARBURST_TEXT_V4"
    STARBURST_TEXT_V45 = "STARBURST_TEXT_V4_5"
    STARBURST_TEXT_V4PLC = "STARBURST_TEXT_V4_PLC"
    STARBURST_TEXT_V5 = "STARBURST_TEXT_V5"
    STARBURST_TEXT_V5PLC = "STARBURST_TEXT_V5_PLC"
    COLLAGE_V1 = "COLLAGE_V1"
    SHOPPING_COLOR_INFO_V1V2 = "SHOPPING_COLOR_INFO_V1_V2"
    SHOPPING_COLOR_INFO_V3 = "SHOPPING_COLOR_INFO_V3"
    SHOPPING_COLOR_INFO_V3WITHOUT_PER_DOMAIN_OUTPUTS = "SHOPPING_COLOR_INFO_V3_WITHOUT_PER_DOMAIN_OUTPUTS"
    SHOPPING_COLOR_SAMPLING_V1 = "SHOPPING_COLOR_SAMPLING_V1"
    FOODNET_WIC_V1 = "FOODNET_WIC_V1"
    FOODNET_WIC_V2 = "FOODNET_WIC_V2"
    SINGLE_IMAGE_HOLISTIC_STABLE = "SINGLE_IMAGE_HOLISTIC_STABLE"
    SINGLE_IMAGE_HOLISTIC_EXP = "SINGLE_IMAGE_HOLISTIC_EXP"
    MOKA_ATTRIBUTES_V1 = "MOKA_ATTRIBUTES_V1"
    MOKA_ATTRIBUTES_V11 = "MOKA_ATTRIBUTES_V1_1"
    MOKA_ATTRIBUTES_V12 = "MOKA_ATTRIBUTES_V1_2"
    MOKA_ATTRIBUTES_V2 = "MOKA_ATTRIBUTES_V2"
    GNN_OCR_EMB_V1 = "GNN_OCR_EMB_V1"
    AKSARA_RPN_LAYOUT = "AKSARA_RPN_LAYOUT"
    GCN_LAYOUT = "GCN_LAYOUT"
    FACE_DETECTION_V1 = "FACE_DETECTION_V1"
    FACE_DETECTION_LANDMARKLESS_V2 = "FACE_DETECTION_LANDMARKLESS_V2"
    FACE_DETECTION_V2 = "FACE_DETECTION_V2"
    PRODUCT_POSE_SHOE_V1 = "PRODUCT_POSE_SHOE_V1"
    GOCR_LATEST = "GOCR_LATEST"
    GOCR_STABLE = "GOCR_STABLE"
    PAGEBURST_V1 = "PAGEBURST_V1"
    PAGEBURST_V2 = "PAGEBURST_V2"
    ADSBURST_V09 = "ADSBURST_V09"
    ADSBURST_COMP_V09 = "ADSBURST_COMP_V09"
    ADSBURST_V1COMP = "ADSBURST_V1_COMP"
    ADSBURST_V1CONCAT = "ADSBURST_V1_CONCAT"
    ADSBURST_BASIC_COAT4V0 = "ADSBURST_BASIC_COAT4_V0"
    ADSBURST_HUBBLE_V1COMP = "ADSBURST_HUBBLE_V1_COMP"
    ADSBURST_HUBBLE_V1CONCAT = "ADSBURST_HUBBLE_V1_CONCAT"
    ADSBURST_DISCOVERY_UNCOMFORTABLE_V1 = "ADSBURST_DISCOVERY_UNCOMFORTABLE_V1"
    ADSBURST_DISCOVERY_NERV_SUBS_V1 = "ADSBURST_DISCOVERY_NERV_SUBS_V1"
    ADSBURST_BASIC_TEXT_TOWER_V0 = "ADSBURST_BASIC_TEXT_TOWER_V0"
    ADSBURST_V2 = "ADSBURST_V2"
    ADSBURST_V2128D = "ADSBURST_V2_128D"
    ADSBURST_V264D = "ADSBURST_V2_64D"
    ADSBURST_V232D = "ADSBURST_V2_32D"
    ADSBURST_V21 = "ADSBURST_V2_1"
    ADSBURST_V21128D = "ADSBURST_V2_1_128D"
    ADSBURST_V2164D = "ADSBURST_V2_1_64D"
    ADSBURST_V2132D = "ADSBURST_V2_1_32D"
    SHOPPING_IMAGE_TRANSFORMATION_UNCROP = "SHOPPING_IMAGE_TRANSFORMATION_UNCROP"
    SHOPPING_IMAGE_TRANSFORMATION_V2 = "SHOPPING_IMAGE_TRANSFORMATION_V2"
    SCREENAI_V1 = "SCREENAI_V1"
    SCREENAI_V2 = "SCREENAI_V2"
    SCREENAI_V2MOBILE = "SCREENAI_V2_MOBILE"
    SCREENAI_CLASSIFIER_V1 = "SCREENAI_CLASSIFIER_V1"
    PERSONNET_V4 = "PERSONNET_V4"
    PERSONNET_V5 = "PERSONNET_V5"
    DEEP_IMAGE_ENGAGINGNESS_V1 = "DEEP_IMAGE_ENGAGINGNESS_V1"

    def visit(
        self,
        signal_version_unspecified: typing.Callable[[], T_Result],
        raid_v1: typing.Callable[[], T_Result],
        raid_v2: typing.Callable[[], T_Result],
        raid_v22: typing.Callable[[], T_Result],
        raid_v2nest: typing.Callable[[], T_Result],
        raid_v3: typing.Callable[[], T_Result],
        raid_foreground_segmenter_v1: typing.Callable[[], T_Result],
        raid_foreground_segmenter_v2: typing.Callable[[], T_Result],
        raid_product_segmenter_v1: typing.Callable[[], T_Result],
        raid_product_segmenter_v2: typing.Callable[[], T_Result],
        barcode_v1: typing.Callable[[], T_Result],
        barcode_v2: typing.Callable[[], T_Result],
        barcode_v3: typing.Callable[[], T_Result],
        logo_deeplogo: typing.Callable[[], T_Result],
        logo_v1: typing.Callable[[], T_Result],
        logo_v2: typing.Callable[[], T_Result],
        logo_v2plus: typing.Callable[[], T_Result],
        logo_mnet_v2: typing.Callable[[], T_Result],
        logo_mnet_v2hate_symbols: typing.Callable[[], T_Result],
        ica_hnet: typing.Callable[[], T_Result],
        ica_inet: typing.Callable[[], T_Result],
        ica_knet: typing.Callable[[], T_Result],
        ica_lnet: typing.Callable[[], T_Result],
        ica_oidv6gnet: typing.Callable[[], T_Result],
        ica_onet: typing.Callable[[], T_Result],
        ica_pnet: typing.Callable[[], T_Result],
        ica_pnet_sensitive: typing.Callable[[], T_Result],
        ica_rnet: typing.Callable[[], T_Result],
        nima_vq_v1: typing.Callable[[], T_Result],
        nima_ava_v1: typing.Callable[[], T_Result],
        nima_vq_v2: typing.Callable[[], T_Result],
        nima_ava_v2: typing.Callable[[], T_Result],
        att_gmail: typing.Callable[[], T_Result],
        att_ms: typing.Callable[[], T_Result],
        im2shop_local_v1: typing.Callable[[], T_Result],
        im2shop_local_v2: typing.Callable[[], T_Result],
        nimby_raw_v0: typing.Callable[[], T_Result],
        nimby_raw_v1: typing.Callable[[], T_Result],
        nimby_tokenizer_v0: typing.Callable[[], T_Result],
        nimby_tokenizer_v1: typing.Callable[[], T_Result],
        im2query_labeled_products_v1: typing.Callable[[], T_Result],
        im2query_labeled_products_v2: typing.Callable[[], T_Result],
        place_emb_v1: typing.Callable[[], T_Result],
        place_emb_v2: typing.Callable[[], T_Result],
        starburst_v3: typing.Callable[[], T_Result],
        starburst_v4: typing.Callable[[], T_Result],
        starburst_v401: typing.Callable[[], T_Result],
        starburst_visual_v4: typing.Callable[[], T_Result],
        starburst_v5: typing.Callable[[], T_Result],
        starburst_v55: typing.Callable[[], T_Result],
        attribute_embedding_v1: typing.Callable[[], T_Result],
        photocat_v1: typing.Callable[[], T_Result],
        photocat_v3: typing.Callable[[], T_Result],
        photocat_v4: typing.Callable[[], T_Result],
        photocat_v5: typing.Callable[[], T_Result],
        starburst_text_v4: typing.Callable[[], T_Result],
        starburst_text_v45: typing.Callable[[], T_Result],
        starburst_text_v4plc: typing.Callable[[], T_Result],
        starburst_text_v5: typing.Callable[[], T_Result],
        starburst_text_v5plc: typing.Callable[[], T_Result],
        collage_v1: typing.Callable[[], T_Result],
        shopping_color_info_v1v2: typing.Callable[[], T_Result],
        shopping_color_info_v3: typing.Callable[[], T_Result],
        shopping_color_info_v3without_per_domain_outputs: typing.Callable[[], T_Result],
        shopping_color_sampling_v1: typing.Callable[[], T_Result],
        foodnet_wic_v1: typing.Callable[[], T_Result],
        foodnet_wic_v2: typing.Callable[[], T_Result],
        single_image_holistic_stable: typing.Callable[[], T_Result],
        single_image_holistic_exp: typing.Callable[[], T_Result],
        moka_attributes_v1: typing.Callable[[], T_Result],
        moka_attributes_v11: typing.Callable[[], T_Result],
        moka_attributes_v12: typing.Callable[[], T_Result],
        moka_attributes_v2: typing.Callable[[], T_Result],
        gnn_ocr_emb_v1: typing.Callable[[], T_Result],
        aksara_rpn_layout: typing.Callable[[], T_Result],
        gcn_layout: typing.Callable[[], T_Result],
        face_detection_v1: typing.Callable[[], T_Result],
        face_detection_landmarkless_v2: typing.Callable[[], T_Result],
        face_detection_v2: typing.Callable[[], T_Result],
        product_pose_shoe_v1: typing.Callable[[], T_Result],
        gocr_latest: typing.Callable[[], T_Result],
        gocr_stable: typing.Callable[[], T_Result],
        pageburst_v1: typing.Callable[[], T_Result],
        pageburst_v2: typing.Callable[[], T_Result],
        adsburst_v09: typing.Callable[[], T_Result],
        adsburst_comp_v09: typing.Callable[[], T_Result],
        adsburst_v1comp: typing.Callable[[], T_Result],
        adsburst_v1concat: typing.Callable[[], T_Result],
        adsburst_basic_coat4v0: typing.Callable[[], T_Result],
        adsburst_hubble_v1comp: typing.Callable[[], T_Result],
        adsburst_hubble_v1concat: typing.Callable[[], T_Result],
        adsburst_discovery_uncomfortable_v1: typing.Callable[[], T_Result],
        adsburst_discovery_nerv_subs_v1: typing.Callable[[], T_Result],
        adsburst_basic_text_tower_v0: typing.Callable[[], T_Result],
        adsburst_v2: typing.Callable[[], T_Result],
        adsburst_v2128d: typing.Callable[[], T_Result],
        adsburst_v264d: typing.Callable[[], T_Result],
        adsburst_v232d: typing.Callable[[], T_Result],
        adsburst_v21: typing.Callable[[], T_Result],
        adsburst_v21128d: typing.Callable[[], T_Result],
        adsburst_v2164d: typing.Callable[[], T_Result],
        adsburst_v2132d: typing.Callable[[], T_Result],
        shopping_image_transformation_uncrop: typing.Callable[[], T_Result],
        shopping_image_transformation_v2: typing.Callable[[], T_Result],
        screenai_v1: typing.Callable[[], T_Result],
        screenai_v2: typing.Callable[[], T_Result],
        screenai_v2mobile: typing.Callable[[], T_Result],
        screenai_classifier_v1: typing.Callable[[], T_Result],
        personnet_v4: typing.Callable[[], T_Result],
        personnet_v5: typing.Callable[[], T_Result],
        deep_image_engagingness_v1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContentSearchFrameStarburstDataSbVersion.SIGNAL_VERSION_UNSPECIFIED:
            return signal_version_unspecified()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_V1:
            return raid_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_V2:
            return raid_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_V22:
            return raid_v22()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_V2NEST:
            return raid_v2nest()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_V3:
            return raid_v3()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_FOREGROUND_SEGMENTER_V1:
            return raid_foreground_segmenter_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_FOREGROUND_SEGMENTER_V2:
            return raid_foreground_segmenter_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_PRODUCT_SEGMENTER_V1:
            return raid_product_segmenter_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.RAID_PRODUCT_SEGMENTER_V2:
            return raid_product_segmenter_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.BARCODE_V1:
            return barcode_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.BARCODE_V2:
            return barcode_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.BARCODE_V3:
            return barcode_v3()
        if self is VideoContentSearchFrameStarburstDataSbVersion.LOGO_DEEPLOGO:
            return logo_deeplogo()
        if self is VideoContentSearchFrameStarburstDataSbVersion.LOGO_V1:
            return logo_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.LOGO_V2:
            return logo_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.LOGO_V2PLUS:
            return logo_v2plus()
        if self is VideoContentSearchFrameStarburstDataSbVersion.LOGO_MNET_V2:
            return logo_mnet_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.LOGO_MNET_V2HATE_SYMBOLS:
            return logo_mnet_v2hate_symbols()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_HNET:
            return ica_hnet()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_INET:
            return ica_inet()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_KNET:
            return ica_knet()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_LNET:
            return ica_lnet()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_OIDV6GNET:
            return ica_oidv6gnet()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_ONET:
            return ica_onet()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_PNET:
            return ica_pnet()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_PNET_SENSITIVE:
            return ica_pnet_sensitive()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ICA_RNET:
            return ica_rnet()
        if self is VideoContentSearchFrameStarburstDataSbVersion.NIMA_VQ_V1:
            return nima_vq_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.NIMA_AVA_V1:
            return nima_ava_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.NIMA_VQ_V2:
            return nima_vq_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.NIMA_AVA_V2:
            return nima_ava_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ATT_GMAIL:
            return att_gmail()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ATT_MS:
            return att_ms()
        if self is VideoContentSearchFrameStarburstDataSbVersion.IM2SHOP_LOCAL_V1:
            return im2shop_local_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.IM2SHOP_LOCAL_V2:
            return im2shop_local_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.NIMBY_RAW_V0:
            return nimby_raw_v0()
        if self is VideoContentSearchFrameStarburstDataSbVersion.NIMBY_RAW_V1:
            return nimby_raw_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.NIMBY_TOKENIZER_V0:
            return nimby_tokenizer_v0()
        if self is VideoContentSearchFrameStarburstDataSbVersion.NIMBY_TOKENIZER_V1:
            return nimby_tokenizer_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.IM2QUERY_LABELED_PRODUCTS_V1:
            return im2query_labeled_products_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.IM2QUERY_LABELED_PRODUCTS_V2:
            return im2query_labeled_products_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PLACE_EMB_V1:
            return place_emb_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PLACE_EMB_V2:
            return place_emb_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_V3:
            return starburst_v3()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_V4:
            return starburst_v4()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_V401:
            return starburst_v401()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_VISUAL_V4:
            return starburst_visual_v4()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_V5:
            return starburst_v5()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_V55:
            return starburst_v55()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ATTRIBUTE_EMBEDDING_V1:
            return attribute_embedding_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PHOTOCAT_V1:
            return photocat_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PHOTOCAT_V3:
            return photocat_v3()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PHOTOCAT_V4:
            return photocat_v4()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PHOTOCAT_V5:
            return photocat_v5()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_TEXT_V4:
            return starburst_text_v4()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_TEXT_V45:
            return starburst_text_v45()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_TEXT_V4PLC:
            return starburst_text_v4plc()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_TEXT_V5:
            return starburst_text_v5()
        if self is VideoContentSearchFrameStarburstDataSbVersion.STARBURST_TEXT_V5PLC:
            return starburst_text_v5plc()
        if self is VideoContentSearchFrameStarburstDataSbVersion.COLLAGE_V1:
            return collage_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SHOPPING_COLOR_INFO_V1V2:
            return shopping_color_info_v1v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SHOPPING_COLOR_INFO_V3:
            return shopping_color_info_v3()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SHOPPING_COLOR_INFO_V3WITHOUT_PER_DOMAIN_OUTPUTS:
            return shopping_color_info_v3without_per_domain_outputs()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SHOPPING_COLOR_SAMPLING_V1:
            return shopping_color_sampling_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.FOODNET_WIC_V1:
            return foodnet_wic_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.FOODNET_WIC_V2:
            return foodnet_wic_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SINGLE_IMAGE_HOLISTIC_STABLE:
            return single_image_holistic_stable()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SINGLE_IMAGE_HOLISTIC_EXP:
            return single_image_holistic_exp()
        if self is VideoContentSearchFrameStarburstDataSbVersion.MOKA_ATTRIBUTES_V1:
            return moka_attributes_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.MOKA_ATTRIBUTES_V11:
            return moka_attributes_v11()
        if self is VideoContentSearchFrameStarburstDataSbVersion.MOKA_ATTRIBUTES_V12:
            return moka_attributes_v12()
        if self is VideoContentSearchFrameStarburstDataSbVersion.MOKA_ATTRIBUTES_V2:
            return moka_attributes_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.GNN_OCR_EMB_V1:
            return gnn_ocr_emb_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.AKSARA_RPN_LAYOUT:
            return aksara_rpn_layout()
        if self is VideoContentSearchFrameStarburstDataSbVersion.GCN_LAYOUT:
            return gcn_layout()
        if self is VideoContentSearchFrameStarburstDataSbVersion.FACE_DETECTION_V1:
            return face_detection_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.FACE_DETECTION_LANDMARKLESS_V2:
            return face_detection_landmarkless_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.FACE_DETECTION_V2:
            return face_detection_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PRODUCT_POSE_SHOE_V1:
            return product_pose_shoe_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.GOCR_LATEST:
            return gocr_latest()
        if self is VideoContentSearchFrameStarburstDataSbVersion.GOCR_STABLE:
            return gocr_stable()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PAGEBURST_V1:
            return pageburst_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PAGEBURST_V2:
            return pageburst_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V09:
            return adsburst_v09()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_COMP_V09:
            return adsburst_comp_v09()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V1COMP:
            return adsburst_v1comp()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V1CONCAT:
            return adsburst_v1concat()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_BASIC_COAT4V0:
            return adsburst_basic_coat4v0()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_HUBBLE_V1COMP:
            return adsburst_hubble_v1comp()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_HUBBLE_V1CONCAT:
            return adsburst_hubble_v1concat()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_DISCOVERY_UNCOMFORTABLE_V1:
            return adsburst_discovery_uncomfortable_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_DISCOVERY_NERV_SUBS_V1:
            return adsburst_discovery_nerv_subs_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_BASIC_TEXT_TOWER_V0:
            return adsburst_basic_text_tower_v0()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V2:
            return adsburst_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V2128D:
            return adsburst_v2128d()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V264D:
            return adsburst_v264d()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V232D:
            return adsburst_v232d()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V21:
            return adsburst_v21()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V21128D:
            return adsburst_v21128d()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V2164D:
            return adsburst_v2164d()
        if self is VideoContentSearchFrameStarburstDataSbVersion.ADSBURST_V2132D:
            return adsburst_v2132d()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SHOPPING_IMAGE_TRANSFORMATION_UNCROP:
            return shopping_image_transformation_uncrop()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SHOPPING_IMAGE_TRANSFORMATION_V2:
            return shopping_image_transformation_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SCREENAI_V1:
            return screenai_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SCREENAI_V2:
            return screenai_v2()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SCREENAI_V2MOBILE:
            return screenai_v2mobile()
        if self is VideoContentSearchFrameStarburstDataSbVersion.SCREENAI_CLASSIFIER_V1:
            return screenai_classifier_v1()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PERSONNET_V4:
            return personnet_v4()
        if self is VideoContentSearchFrameStarburstDataSbVersion.PERSONNET_V5:
            return personnet_v5()
        if self is VideoContentSearchFrameStarburstDataSbVersion.DEEP_IMAGE_ENGAGINGNESS_V1:
            return deep_image_engagingness_v1()
