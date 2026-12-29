

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoVideoStreamInfoTimedTextStreamCodecId(enum.StrEnum):
    """
    Codec information.
    """

    CODEC_ID_NONE = "CODEC_ID_NONE"
    CODEC_ID_MPEG1VIDEO = "CODEC_ID_MPEG1VIDEO"
    CODEC_ID_MPEG2VIDEO = "CODEC_ID_MPEG2VIDEO"
    CODEC_ID_MPEG2VIDEO_XVMC = "CODEC_ID_MPEG2VIDEO_XVMC"
    CODEC_ID_H261 = "CODEC_ID_H261"
    CODEC_ID_H263 = "CODEC_ID_H263"
    CODEC_ID_RV10 = "CODEC_ID_RV10"
    CODEC_ID_RV20 = "CODEC_ID_RV20"
    CODEC_ID_MJPEG = "CODEC_ID_MJPEG"
    CODEC_ID_MJPEGB = "CODEC_ID_MJPEGB"
    CODEC_ID_LJPEG = "CODEC_ID_LJPEG"
    CODEC_ID_SP5X = "CODEC_ID_SP5X"
    CODEC_ID_JPEGLS = "CODEC_ID_JPEGLS"
    CODEC_ID_MPEG4 = "CODEC_ID_MPEG4"
    CODEC_ID_RAWVIDEO = "CODEC_ID_RAWVIDEO"
    CODEC_ID_MSMPEG4V1 = "CODEC_ID_MSMPEG4V1"
    CODEC_ID_MSMPEG4V2 = "CODEC_ID_MSMPEG4V2"
    CODEC_ID_MSMPEG4V3 = "CODEC_ID_MSMPEG4V3"
    CODEC_ID_WMV1 = "CODEC_ID_WMV1"
    CODEC_ID_WMV2 = "CODEC_ID_WMV2"
    CODEC_ID_H263P = "CODEC_ID_H263P"
    CODEC_ID_H263I = "CODEC_ID_H263I"
    CODEC_ID_FLV1 = "CODEC_ID_FLV1"
    CODEC_ID_SVQ1 = "CODEC_ID_SVQ1"
    CODEC_ID_SVQ3 = "CODEC_ID_SVQ3"
    CODEC_ID_DVVIDEO = "CODEC_ID_DVVIDEO"
    CODEC_ID_HUFFYUV = "CODEC_ID_HUFFYUV"
    CODEC_ID_CYUV = "CODEC_ID_CYUV"
    CODEC_ID_H264 = "CODEC_ID_H264"
    CODEC_ID_INDEO3 = "CODEC_ID_INDEO3"
    CODEC_ID_VP3 = "CODEC_ID_VP3"
    CODEC_ID_THEORA = "CODEC_ID_THEORA"
    CODEC_ID_ASV1 = "CODEC_ID_ASV1"
    CODEC_ID_ASV2 = "CODEC_ID_ASV2"
    CODEC_ID_FFV1 = "CODEC_ID_FFV1"
    CODEC_ID4XM = "CODEC_ID_4XM"
    CODEC_ID_VCR1 = "CODEC_ID_VCR1"
    CODEC_ID_CLJR = "CODEC_ID_CLJR"
    CODEC_ID_MDEC = "CODEC_ID_MDEC"
    CODEC_ID_ROQ = "CODEC_ID_ROQ"
    CODEC_ID_INTERPLAY_VIDEO = "CODEC_ID_INTERPLAY_VIDEO"
    CODEC_ID_XAN_WC3 = "CODEC_ID_XAN_WC3"
    CODEC_ID_XAN_WC4 = "CODEC_ID_XAN_WC4"
    CODEC_ID_RPZA = "CODEC_ID_RPZA"
    CODEC_ID_CINEPAK = "CODEC_ID_CINEPAK"
    CODEC_ID_WS_VQA = "CODEC_ID_WS_VQA"
    CODEC_ID_MSRLE = "CODEC_ID_MSRLE"
    CODEC_ID_MSVIDEO1 = "CODEC_ID_MSVIDEO1"
    CODEC_ID_IDCIN = "CODEC_ID_IDCIN"
    CODEC_ID8BPS = "CODEC_ID_8BPS"
    CODEC_ID_SMC = "CODEC_ID_SMC"
    CODEC_ID_FLIC = "CODEC_ID_FLIC"
    CODEC_ID_TRUEMOTION1 = "CODEC_ID_TRUEMOTION1"
    CODEC_ID_VMDVIDEO = "CODEC_ID_VMDVIDEO"
    CODEC_ID_MSZH = "CODEC_ID_MSZH"
    CODEC_ID_ZLIB = "CODEC_ID_ZLIB"
    CODEC_ID_QTRLE = "CODEC_ID_QTRLE"
    CODEC_ID_SNOW = "CODEC_ID_SNOW"
    CODEC_ID_TSCC = "CODEC_ID_TSCC"
    CODEC_ID_ULTI = "CODEC_ID_ULTI"
    CODEC_ID_QDRAW = "CODEC_ID_QDRAW"
    CODEC_ID_VIXL = "CODEC_ID_VIXL"
    CODEC_ID_QPEG = "CODEC_ID_QPEG"
    CODEC_ID_XVID = "CODEC_ID_XVID"
    CODEC_ID_PNG = "CODEC_ID_PNG"
    CODEC_ID_PPM = "CODEC_ID_PPM"
    CODEC_ID_PBM = "CODEC_ID_PBM"
    CODEC_ID_PGM = "CODEC_ID_PGM"
    CODEC_ID_PGMYUV = "CODEC_ID_PGMYUV"
    CODEC_ID_PAM = "CODEC_ID_PAM"
    CODEC_ID_FFVHUFF = "CODEC_ID_FFVHUFF"
    CODEC_ID_RV30 = "CODEC_ID_RV30"
    CODEC_ID_RV40 = "CODEC_ID_RV40"
    CODEC_ID_VC1 = "CODEC_ID_VC1"
    CODEC_ID_WMV3 = "CODEC_ID_WMV3"
    CODEC_ID_LOCO = "CODEC_ID_LOCO"
    CODEC_ID_WNV1 = "CODEC_ID_WNV1"
    CODEC_ID_AASC = "CODEC_ID_AASC"
    CODEC_ID_INDEO2 = "CODEC_ID_INDEO2"
    CODEC_ID_FRAPS = "CODEC_ID_FRAPS"
    CODEC_ID_TRUEMOTION2 = "CODEC_ID_TRUEMOTION2"
    CODEC_ID_BMP = "CODEC_ID_BMP"
    CODEC_ID_CSCD = "CODEC_ID_CSCD"
    CODEC_ID_MMVIDEO = "CODEC_ID_MMVIDEO"
    CODEC_ID_ZMBV = "CODEC_ID_ZMBV"
    CODEC_ID_AVS = "CODEC_ID_AVS"
    CODEC_ID_SMACKVIDEO = "CODEC_ID_SMACKVIDEO"
    CODEC_ID_NUV = "CODEC_ID_NUV"
    CODEC_ID_KMVC = "CODEC_ID_KMVC"
    CODEC_ID_FLASHSV = "CODEC_ID_FLASHSV"
    CODEC_ID_CAVS = "CODEC_ID_CAVS"
    CODEC_ID_JPEG2000 = "CODEC_ID_JPEG2000"
    CODEC_ID_VMNC = "CODEC_ID_VMNC"
    CODEC_ID_VP5 = "CODEC_ID_VP5"
    CODEC_ID_VP6 = "CODEC_ID_VP6"
    CODEC_ID_VP6F = "CODEC_ID_VP6F"
    CODEC_ID_TARGA = "CODEC_ID_TARGA"
    CODEC_ID_DSICINVIDEO = "CODEC_ID_DSICINVIDEO"
    CODEC_ID_TIERTEXSEQVIDEO = "CODEC_ID_TIERTEXSEQVIDEO"
    CODEC_ID_TIFF = "CODEC_ID_TIFF"
    CODEC_ID_GIF = "CODEC_ID_GIF"
    CODEC_ID_FFH264 = "CODEC_ID_FFH264"
    CODEC_ID_DXA = "CODEC_ID_DXA"
    CODEC_ID_DNXHD = "CODEC_ID_DNXHD"
    CODEC_ID_THP = "CODEC_ID_THP"
    CODEC_ID_SGI = "CODEC_ID_SGI"
    CODEC_ID_C93 = "CODEC_ID_C93"
    CODEC_ID_BETHSOFTVID = "CODEC_ID_BETHSOFTVID"
    CODEC_ID_PTX = "CODEC_ID_PTX"
    CODEC_ID_TXD = "CODEC_ID_TXD"
    CODEC_ID_VP6A = "CODEC_ID_VP6A"
    CODEC_ID_AMV = "CODEC_ID_AMV"
    CODEC_ID_VB = "CODEC_ID_VB"
    CODEC_ID_PCX = "CODEC_ID_PCX"
    CODEC_ID_SUNRAST = "CODEC_ID_SUNRAST"
    CODEC_ID_INDEO4 = "CODEC_ID_INDEO4"
    CODEC_ID_INDEO5 = "CODEC_ID_INDEO5"
    CODEC_ID_MIMIC = "CODEC_ID_MIMIC"
    CODEC_ID_RL2 = "CODEC_ID_RL2"
    CODEC_ID8SVX_EXP = "CODEC_ID_8SVX_EXP"
    CODEC_ID8SVX_FIB = "CODEC_ID_8SVX_FIB"
    CODEC_ID_ESCAPE124 = "CODEC_ID_ESCAPE124"
    CODEC_ID_DIRAC = "CODEC_ID_DIRAC"
    CODEC_ID_BFI = "CODEC_ID_BFI"
    CODEC_ID_CMV = "CODEC_ID_CMV"
    CODEC_ID_MOTIONPIXELS = "CODEC_ID_MOTIONPIXELS"
    CODEC_ID_TGV = "CODEC_ID_TGV"
    CODEC_ID_TGQ = "CODEC_ID_TGQ"
    CODEC_ID_TQI = "CODEC_ID_TQI"
    CODEC_ID_AURA = "CODEC_ID_AURA"
    CODEC_ID_AURA2 = "CODEC_ID_AURA2"
    CODEC_ID_V210X = "CODEC_ID_V210X"
    CODEC_ID_TMV = "CODEC_ID_TMV"
    CODEC_ID_V210 = "CODEC_ID_V210"
    CODEC_ID_DPX = "CODEC_ID_DPX"
    CODEC_ID_MAD = "CODEC_ID_MAD"
    CODEC_ID_FRWU = "CODEC_ID_FRWU"
    CODEC_ID_VP8 = "CODEC_ID_VP8"
    CODEC_ID_APPLE_PRORES_NQ = "CODEC_ID_APPLE_PRORES_NQ"
    CODEC_ID_APPLE_PRORES_HQ = "CODEC_ID_APPLE_PRORES_HQ"
    CODEC_ID_FLASHSV2 = "CODEC_ID_FLASHSV2"
    CODEC_ID_CDGRAPHICS = "CODEC_ID_CDGRAPHICS"
    CODEC_ID_R210 = "CODEC_ID_R210"
    CODEC_ID_ANM = "CODEC_ID_ANM"
    CODEC_ID_BINKVIDEO = "CODEC_ID_BINKVIDEO"
    CODEC_ID_IFF_ILBM = "CODEC_ID_IFF_ILBM"
    CODEC_ID_IFF_BYTERUN1 = "CODEC_ID_IFF_BYTERUN1"
    CODEC_ID_KGV1 = "CODEC_ID_KGV1"
    CODEC_ID_YOP = "CODEC_ID_YOP"
    CODEC_ID_PICTOR = "CODEC_ID_PICTOR"
    CODEC_ID_APPLE_PRORES_LT = "CODEC_ID_APPLE_PRORES_LT"
    CODEC_ID_APPLE_PRORES_PROXY = "CODEC_ID_APPLE_PRORES_PROXY"
    CODEC_ID_APPLE_PRORES4444 = "CODEC_ID_APPLE_PRORES_4444"
    CODEC_ID_APPLE_PIXLET = "CODEC_ID_APPLE_PIXLET"
    CODEC_ID_G2M = "CODEC_ID_G2M"
    CODEC_ID_PRORES = "CODEC_ID_PRORES"
    CODEC_ID_ANSI = "CODEC_ID_ANSI"
    CODEC_ID_A64MULTI = "CODEC_ID_A64_MULTI"
    CODEC_ID_A64MULTI5 = "CODEC_ID_A64_MULTI5"
    CODEC_ID_R10K = "CODEC_ID_R10K"
    CODEC_ID_MXPEG = "CODEC_ID_MXPEG"
    CODEC_ID_LAGARITH = "CODEC_ID_LAGARITH"
    CODEC_ID_JV = "CODEC_ID_JV"
    CODEC_ID_DFA = "CODEC_ID_DFA"
    CODEC_ID_WMV3IMAGE = "CODEC_ID_WMV3IMAGE"
    CODEC_ID_VC1IMAGE = "CODEC_ID_VC1IMAGE"
    CODEC_ID_UTVIDEO = "CODEC_ID_UTVIDEO"
    CODEC_ID_BMV_VIDEO = "CODEC_ID_BMV_VIDEO"
    CODEC_ID_VBLE = "CODEC_ID_VBLE"
    CODEC_ID_DXTORY = "CODEC_ID_DXTORY"
    CODEC_ID_V410 = "CODEC_ID_V410"
    CODEC_ID_XWD = "CODEC_ID_XWD"
    CODEC_ID_CDXL = "CODEC_ID_CDXL"
    CODEC_ID_XBM = "CODEC_ID_XBM"
    CODEC_ID_ZEROCODEC = "CODEC_ID_ZEROCODEC"
    CODEC_ID_MSS1 = "CODEC_ID_MSS1"
    CODEC_ID_MSA1 = "CODEC_ID_MSA1"
    CODEC_ID_TSCC2 = "CODEC_ID_TSCC2"
    CODEC_ID_MTS2 = "CODEC_ID_MTS2"
    CODEC_ID_CLLC = "CODEC_ID_CLLC"
    CODEC_ID_MSS2 = "CODEC_ID_MSS2"
    CODEC_ID_Y41P = "CODEC_ID_Y41P"
    CODEC_ID_ESCAPE130 = "CODEC_ID_ESCAPE130"
    CODEC_ID_EXR = "CODEC_ID_EXR"
    CODEC_ID_AVRP = "CODEC_ID_AVRP"
    CODEC_ID_AVUI = "CODEC_ID_AVUI"
    CODEC_ID_AYUV = "CODEC_ID_AYUV"
    CODEC_ID_V308 = "CODEC_ID_V308"
    CODEC_ID_V408 = "CODEC_ID_V408"
    CODEC_ID_YUV4 = "CODEC_ID_YUV4"
    CODEC_ID_SANM = "CODEC_ID_SANM"
    CODEC_ID_PAF_VIDEO = "CODEC_ID_PAF_VIDEO"
    CODEC_ID_AVRN = "CODEC_ID_AVRN"
    CODEC_ID_CPIA = "CODEC_ID_CPIA"
    CODEC_ID_VP9 = "CODEC_ID_VP9"
    CODEC_ID_H265 = "CODEC_ID_H265"
    CODEC_ID_CFHD = "CODEC_ID_CFHD"
    CODEC_ID_AV1 = "CODEC_ID_AV1"
    CODEC_ID_AIC = "CODEC_ID_AIC"
    CODEC_ID_ALIAS_PIX = "CODEC_ID_ALIAS_PIX"
    CODEC_ID_APNG = "CODEC_ID_APNG"
    CODEC_ID_BRENDER_PIX = "CODEC_ID_BRENDER_PIX"
    CODEC_ID_CLEARVIDEO = "CODEC_ID_CLEARVIDEO"
    CODEC_ID_DDS = "CODEC_ID_DDS"
    CODEC_ID_DXV = "CODEC_ID_DXV"
    CODEC_ID_FIC = "CODEC_ID_FIC"
    CODEC_ID_FITS = "CODEC_ID_FITS"
    CODEC_ID_FMVC = "CODEC_ID_FMVC"
    CODEC_ID_GDV = "CODEC_ID_GDV"
    CODEC_ID_HAP = "CODEC_ID_HAP"
    CODEC_ID_HNM4VIDEO = "CODEC_ID_HNM4_VIDEO"
    CODEC_ID_HQ_HQA = "CODEC_ID_HQ_HQA"
    CODEC_ID_HQX = "CODEC_ID_HQX"
    CODEC_ID_M101 = "CODEC_ID_M101"
    CODEC_ID_MAGICYUV = "CODEC_ID_MAGICYUV"
    CODEC_ID_MSCC = "CODEC_ID_MSCC"
    CODEC_ID_MVC1 = "CODEC_ID_MVC1"
    CODEC_ID_MVC2 = "CODEC_ID_MVC2"
    CODEC_ID_PIXLET = "CODEC_ID_PIXLET"
    CODEC_ID_PSD = "CODEC_ID_PSD"
    CODEC_ID_RSCC = "CODEC_ID_RSCC"
    CODEC_ID_SCPR = "CODEC_ID_SCPR"
    CODEC_ID_SCREENPRESSO = "CODEC_ID_SCREENPRESSO"
    CODEC_ID_SGIRLE = "CODEC_ID_SGIRLE"
    CODEC_ID_SHEERVIDEO = "CODEC_ID_SHEERVIDEO"
    CODEC_ID_SMVJPEG = "CODEC_ID_SMVJPEG"
    CODEC_ID_SPEEDHQ = "CODEC_ID_SPEEDHQ"
    CODEC_ID_SRGC = "CODEC_ID_SRGC"
    CODEC_ID_TARGA_Y216 = "CODEC_ID_TARGA_Y216"
    CODEC_ID_TDSC = "CODEC_ID_TDSC"
    CODEC_ID_TRUEMOTION2RT = "CODEC_ID_TRUEMOTION2RT"
    CODEC_ID_VP7 = "CODEC_ID_VP7"
    CODEC_ID_BITPACKED = "CODEC_ID_BITPACKED"
    CODEC_ID_WEBP = "CODEC_ID_WEBP"
    CODEC_ID_XFACE = "CODEC_ID_XFACE"
    CODEC_ID_XPM = "CODEC_ID_XPM"
    CODEC_ID_YLC = "CODEC_ID_YLC"
    CODEC_ID012V = "CODEC_ID_012V"
    CODEC_ID_AVS2 = "CODEC_ID_AVS2"
    CODEC_ID_IMM4 = "CODEC_ID_IMM4"
    CODEC_ID_MWSC = "CODEC_ID_MWSC"
    CODEC_ID_PROSUMER = "CODEC_ID_PROSUMER"
    CODEC_ID_RASC = "CODEC_ID_RASC"
    CODEC_ID_WCMV = "CODEC_ID_WCMV"
    CODEC_ID_UNKNOWN = "CODEC_ID_UNKNOWN"
    CODEC_ID_PCM_S16LE = "CODEC_ID_PCM_S16LE"
    CODEC_ID_PCM_S16BE = "CODEC_ID_PCM_S16BE"
    CODEC_ID_PCM_U16LE = "CODEC_ID_PCM_U16LE"
    CODEC_ID_PCM_U16BE = "CODEC_ID_PCM_U16BE"
    CODEC_ID_PCM_S8 = "CODEC_ID_PCM_S8"
    CODEC_ID_PCM_U8 = "CODEC_ID_PCM_U8"
    CODEC_ID_PCM_MULAW = "CODEC_ID_PCM_MULAW"
    CODEC_ID_PCM_ALAW = "CODEC_ID_PCM_ALAW"
    CODEC_ID_PCM_S32LE = "CODEC_ID_PCM_S32LE"
    CODEC_ID_PCM_S32BE = "CODEC_ID_PCM_S32BE"
    CODEC_ID_PCM_U32LE = "CODEC_ID_PCM_U32LE"
    CODEC_ID_PCM_U32BE = "CODEC_ID_PCM_U32BE"
    CODEC_ID_PCM_S24LE = "CODEC_ID_PCM_S24LE"
    CODEC_ID_PCM_S24BE = "CODEC_ID_PCM_S24BE"
    CODEC_ID_PCM_U24LE = "CODEC_ID_PCM_U24LE"
    CODEC_ID_PCM_U24BE = "CODEC_ID_PCM_U24BE"
    CODEC_ID_PCM_S24DAUD = "CODEC_ID_PCM_S24DAUD"
    CODEC_ID_PCM_ZORK = "CODEC_ID_PCM_ZORK"
    CODEC_ID_PCM_S16LE_PLANAR = "CODEC_ID_PCM_S16LE_PLANAR"
    CODEC_ID_PCM_DVD = "CODEC_ID_PCM_DVD"
    CODEC_ID_PCM_F32BE = "CODEC_ID_PCM_F32BE"
    CODEC_ID_PCM_F32LE = "CODEC_ID_PCM_F32LE"
    CODEC_ID_PCM_F64BE = "CODEC_ID_PCM_F64BE"
    CODEC_ID_PCM_F64LE = "CODEC_ID_PCM_F64LE"
    CODEC_ID_PCM_BLURAY = "CODEC_ID_PCM_BLURAY"
    CODEC_ID_PCM_LXF = "CODEC_ID_PCM_LXF"
    CODEC_ID_S302M = "CODEC_ID_S302M"
    CODEC_ID_PCM_S8PLANAR = "CODEC_ID_PCM_S8_PLANAR"
    CODEC_ID_PCM_S24LE_PLANAR = "CODEC_ID_PCM_S24LE_PLANAR"
    CODEC_ID_PCM_S32LE_PLANAR = "CODEC_ID_PCM_S32LE_PLANAR"
    CODEC_ID_PCM_S16BE_PLANAR = "CODEC_ID_PCM_S16BE_PLANAR"
    CODEC_ID_PCM_S64LE = "CODEC_ID_PCM_S64LE"
    CODEC_ID_PCM_S64BE = "CODEC_ID_PCM_S64BE"
    CODEC_ID_PCM_F16LE = "CODEC_ID_PCM_F16LE"
    CODEC_ID_PCM_F24LE = "CODEC_ID_PCM_F24LE"
    CODEC_ID_ADPCM_IMA_QT = "CODEC_ID_ADPCM_IMA_QT"
    CODEC_ID_ADPCM_IMA_WAV = "CODEC_ID_ADPCM_IMA_WAV"
    CODEC_ID_ADPCM_IMA_DK3 = "CODEC_ID_ADPCM_IMA_DK3"
    CODEC_ID_ADPCM_IMA_DK4 = "CODEC_ID_ADPCM_IMA_DK4"
    CODEC_ID_ADPCM_IMA_WS = "CODEC_ID_ADPCM_IMA_WS"
    CODEC_ID_ADPCM_IMA_SMJPEG = "CODEC_ID_ADPCM_IMA_SMJPEG"
    CODEC_ID_ADPCM_MS = "CODEC_ID_ADPCM_MS"
    CODEC_ID_ADPCM4XM = "CODEC_ID_ADPCM_4XM"
    CODEC_ID_ADPCM_XA = "CODEC_ID_ADPCM_XA"
    CODEC_ID_ADPCM_ADX = "CODEC_ID_ADPCM_ADX"
    CODEC_ID_ADPCM_EA = "CODEC_ID_ADPCM_EA"
    CODEC_ID_ADPCM_G726 = "CODEC_ID_ADPCM_G726"
    CODEC_ID_ADPCM_CT = "CODEC_ID_ADPCM_CT"
    CODEC_ID_ADPCM_SWF = "CODEC_ID_ADPCM_SWF"
    CODEC_ID_ADPCM_YAMAHA = "CODEC_ID_ADPCM_YAMAHA"
    CODEC_ID_ADPCM_SBPRO4 = "CODEC_ID_ADPCM_SBPRO_4"
    CODEC_ID_ADPCM_SBPRO3 = "CODEC_ID_ADPCM_SBPRO_3"
    CODEC_ID_ADPCM_SBPRO2 = "CODEC_ID_ADPCM_SBPRO_2"
    CODEC_ID_ADPCM_THP = "CODEC_ID_ADPCM_THP"
    CODEC_ID_ADPCM_IMA_AMV = "CODEC_ID_ADPCM_IMA_AMV"
    CODEC_ID_ADPCM_EA_R1 = "CODEC_ID_ADPCM_EA_R1"
    CODEC_ID_ADPCM_EA_R3 = "CODEC_ID_ADPCM_EA_R3"
    CODEC_ID_ADPCM_EA_R2 = "CODEC_ID_ADPCM_EA_R2"
    CODEC_ID_ADPCM_IMA_EA_SEAD = "CODEC_ID_ADPCM_IMA_EA_SEAD"
    CODEC_ID_ADPCM_IMA_EA_EACS = "CODEC_ID_ADPCM_IMA_EA_EACS"
    CODEC_ID_ADPCM_EA_XAS = "CODEC_ID_ADPCM_EA_XAS"
    CODEC_ID_ADPCM_EA_MAXIS_XA = "CODEC_ID_ADPCM_EA_MAXIS_XA"
    CODEC_ID_ADPCM_IMA_ISS = "CODEC_ID_ADPCM_IMA_ISS"
    CODEC_ID_ADPCM_G722 = "CODEC_ID_ADPCM_G722"
    CODEC_ID_ADPCM_IMA_APC = "CODEC_ID_ADPCM_IMA_APC"
    CODEC_ID_VIMA = "CODEC_ID_VIMA"
    CODEC_ID_ADPCM_AFC = "CODEC_ID_ADPCM_AFC"
    CODEC_ID_ADPCM_IMA_OKI = "CODEC_ID_ADPCM_IMA_OKI"
    CODEC_ID_ADPCM_DTK = "CODEC_ID_ADPCM_DTK"
    CODEC_ID_ADPCM_IMA_RAD = "CODEC_ID_ADPCM_IMA_RAD"
    CODEC_ID_ADPCM_G726LE = "CODEC_ID_ADPCM_G726LE"
    CODEC_ID_ADPCM_THP_LE = "CODEC_ID_ADPCM_THP_LE"
    CODEC_ID_ADPCM_PSX = "CODEC_ID_ADPCM_PSX"
    CODEC_ID_ADPCM_AICA = "CODEC_ID_ADPCM_AICA"
    CODEC_ID_ADPCM_IMA_DAT4 = "CODEC_ID_ADPCM_IMA_DAT4"
    CODEC_ID_ADPCM_MTAF = "CODEC_ID_ADPCM_MTAF"
    CODEC_ID_ADPCM_VIMA = "CODEC_ID_ADPCM_VIMA"
    CODEC_ID_AMR_NB = "CODEC_ID_AMR_NB"
    CODEC_ID_AMR_WB = "CODEC_ID_AMR_WB"
    CODEC_ID_RA144 = "CODEC_ID_RA_144"
    CODEC_ID_RA288 = "CODEC_ID_RA_288"
    CODEC_ID_ROQ_DPCM = "CODEC_ID_ROQ_DPCM"
    CODEC_ID_INTERPLAY_DPCM = "CODEC_ID_INTERPLAY_DPCM"
    CODEC_ID_XAN_DPCM = "CODEC_ID_XAN_DPCM"
    CODEC_ID_SOL_DPCM = "CODEC_ID_SOL_DPCM"
    CODEC_ID_GREMLIN_DPCM = "CODEC_ID_GREMLIN_DPCM"
    CODEC_ID_SDX2DPCM = "CODEC_ID_SDX2_DPCM"
    CODEC_ID_MP2 = "CODEC_ID_MP2"
    CODEC_ID_MP3 = "CODEC_ID_MP3"
    CODEC_ID_AAC = "CODEC_ID_AAC"
    CODEC_ID_MPEG4AAC_DEPRECATED = "CODEC_ID_MPEG4AAC_DEPRECATED"
    CODEC_ID_AC3 = "CODEC_ID_AC3"
    CODEC_ID_DTS = "CODEC_ID_DTS"
    CODEC_ID_VORBIS = "CODEC_ID_VORBIS"
    CODEC_ID_DVAUDIO = "CODEC_ID_DVAUDIO"
    CODEC_ID_WMAV1 = "CODEC_ID_WMAV1"
    CODEC_ID_WMAV2 = "CODEC_ID_WMAV2"
    CODEC_ID_MACE3 = "CODEC_ID_MACE3"
    CODEC_ID_MACE6 = "CODEC_ID_MACE6"
    CODEC_ID_VMDAUDIO = "CODEC_ID_VMDAUDIO"
    CODEC_ID_SONIC = "CODEC_ID_SONIC"
    CODEC_ID_SONIC_LS = "CODEC_ID_SONIC_LS"
    CODEC_ID_FLAC = "CODEC_ID_FLAC"
    CODEC_ID_MP3ADU = "CODEC_ID_MP3ADU"
    CODEC_ID_MP3ON4 = "CODEC_ID_MP3ON4"
    CODEC_ID_SHORTEN = "CODEC_ID_SHORTEN"
    CODEC_ID_ALAC = "CODEC_ID_ALAC"
    CODEC_ID_WESTWOOD_SND1 = "CODEC_ID_WESTWOOD_SND1"
    CODEC_ID_GSM = "CODEC_ID_GSM"
    CODEC_ID_QDM2 = "CODEC_ID_QDM2"
    CODEC_ID_COOK = "CODEC_ID_COOK"
    CODEC_ID_TRUESPEECH = "CODEC_ID_TRUESPEECH"
    CODEC_ID_TTA = "CODEC_ID_TTA"
    CODEC_ID_SMACKAUDIO = "CODEC_ID_SMACKAUDIO"
    CODEC_ID_QCELP = "CODEC_ID_QCELP"
    CODEC_ID_WAVPACK = "CODEC_ID_WAVPACK"
    CODEC_ID_DSICINAUDIO = "CODEC_ID_DSICINAUDIO"
    CODEC_ID_ASAO = "CODEC_ID_ASAO"
    CODEC_ID_NELLYMOSER = "CODEC_ID_NELLYMOSER"
    CODEC_ID_WMAVOICE = "CODEC_ID_WMAVOICE"
    CODEC_ID_WMAPRO = "CODEC_ID_WMAPRO"
    CODEC_ID_WMALOSSLESS = "CODEC_ID_WMALOSSLESS"
    CODEC_ID_IMC = "CODEC_ID_IMC"
    CODEC_ID_MUSEPACK7 = "CODEC_ID_MUSEPACK7"
    CODEC_ID_MLP = "CODEC_ID_MLP"
    CODEC_ID_GSM_MS = "CODEC_ID_GSM_MS"
    CODEC_ID_ATRAC3 = "CODEC_ID_ATRAC3"
    CODEC_ID_VOXWARE = "CODEC_ID_VOXWARE"
    CODEC_ID_APE = "CODEC_ID_APE"
    CODEC_ID_MUSEPACK8 = "CODEC_ID_MUSEPACK8"
    CODEC_ID_SPEEX = "CODEC_ID_SPEEX"
    CODEC_ID_ATRAC3P = "CODEC_ID_ATRAC3P"
    CODEC_ID_EAC3 = "CODEC_ID_EAC3"
    CODEC_ID_SIPR = "CODEC_ID_SIPR"
    CODEC_ID_MP1 = "CODEC_ID_MP1"
    CODEC_ID_TWINVQ = "CODEC_ID_TWINVQ"
    CODEC_ID_TRUEHD = "CODEC_ID_TRUEHD"
    CODEC_ID_MP4ALS = "CODEC_ID_MP4ALS"
    CODEC_ID_ATRAC1 = "CODEC_ID_ATRAC1"
    CODEC_ID_BINKAUDIO_RDFT = "CODEC_ID_BINKAUDIO_RDFT"
    CODEC_ID_BINKAUDIO_DCT = "CODEC_ID_BINKAUDIO_DCT"
    CODEC_ID_AAC_LATM = "CODEC_ID_AAC_LATM"
    CODEC_ID_QDMC = "CODEC_ID_QDMC"
    CODEC_ID_CELT = "CODEC_ID_CELT"
    CODEC_ID_G7231 = "CODEC_ID_G723_1"
    CODEC_ID_G729 = "CODEC_ID_G729"
    CODEC_ID_BMV_AUDIO = "CODEC_ID_BMV_AUDIO"
    CODEC_ID_RALF = "CODEC_ID_RALF"
    CODEC_ID_IAC = "CODEC_ID_IAC"
    CODEC_ID_ILBC = "CODEC_ID_ILBC"
    CODEC_ID_FFWAVESYNTH = "CODEC_ID_FFWAVESYNTH"
    CODEC_ID8SVX_RAW = "CODEC_ID_8SVX_RAW"
    CODEC_ID_PAF_AUDIO = "CODEC_ID_PAF_AUDIO"
    CODEC_ID_OPUS = "CODEC_ID_OPUS"
    CODEC_ID_ATRAC3AL = "CODEC_ID_ATRAC3AL"
    CODEC_ID_ATRAC3PAL = "CODEC_ID_ATRAC3PAL"
    CODEC_ID_DOLBY_E = "CODEC_ID_DOLBY_E"
    CODEC_ID_DSD_LSBF = "CODEC_ID_DSD_LSBF"
    CODEC_ID_DSD_MSBF = "CODEC_ID_DSD_MSBF"
    CODEC_ID_DSD_LSBF_PLANAR = "CODEC_ID_DSD_LSBF_PLANAR"
    CODEC_ID_DSD_MSBF_PLANAR = "CODEC_ID_DSD_MSBF_PLANAR"
    CODEC_ID_DSS_SP = "CODEC_ID_DSS_SP"
    CODEC_ID_DST = "CODEC_ID_DST"
    CODEC_ID_EVRC = "CODEC_ID_EVRC"
    CODEC_ID_INTERPLAY_ACM = "CODEC_ID_INTERPLAY_ACM"
    CODEC_ID_METASOUND = "CODEC_ID_METASOUND"
    CODEC_ID_ON2AVC = "CODEC_ID_ON2AVC"
    CODEC_ID_TAK = "CODEC_ID_TAK"
    CODEC_ID_XMA1 = "CODEC_ID_XMA1"
    CODEC_ID_XMA2 = "CODEC_ID_XMA2"
    CODEC_ID_COMFORT_NOISE = "CODEC_ID_COMFORT_NOISE"
    CODEC_ID_APTX = "CODEC_ID_APTX"
    CODEC_ID_APTX_HD = "CODEC_ID_APTX_HD"
    CODEC_ID_SBC = "CODEC_ID_SBC"
    CODEC_ID_ATRAC9 = "CODEC_ID_ATRAC9"
    CODEC_ID_CODEC2 = "CODEC_ID_CODEC2"
    CODEC_ID_OGGTHEORA_DEPRECATED = "CODEC_ID_OGGTHEORA_DEPRECATED"
    CODEC_ID_DVD_SUBTITLE = "CODEC_ID_DVD_SUBTITLE"
    CODEC_ID_DVB_SUBTITLE = "CODEC_ID_DVB_SUBTITLE"
    CODEC_ID_TEXT = "CODEC_ID_TEXT"
    CODEC_ID_XSUB = "CODEC_ID_XSUB"
    CODEC_ID_SSA = "CODEC_ID_SSA"
    CODEC_ID_MOV_TEXT = "CODEC_ID_MOV_TEXT"
    CODEC_ID_HDMV_PGS_SUBTITLE = "CODEC_ID_HDMV_PGS_SUBTITLE"
    CODEC_ID_DVB_TELETEXT = "CODEC_ID_DVB_TELETEXT"
    CODEC_ID_SRT = "CODEC_ID_SRT"
    CODEC_ID_MICRODVD = "CODEC_ID_MICRODVD"
    CODEC_ID_EIA608 = "CODEC_ID_EIA_608"
    CODEC_ID_JACOSUB = "CODEC_ID_JACOSUB"
    CODEC_ID_SAMI = "CODEC_ID_SAMI"
    CODEC_ID_REALTEXT = "CODEC_ID_REALTEXT"
    CODEC_ID_SUBVIEWER = "CODEC_ID_SUBVIEWER"
    CODEC_ID_SUBRIP = "CODEC_ID_SUBRIP"
    CODEC_ID_WEBVTT = "CODEC_ID_WEBVTT"
    CODEC_ID_ASS = "CODEC_ID_ASS"
    CODEC_ID_MPL2 = "CODEC_ID_MPL2"
    CODEC_ID_PJS = "CODEC_ID_PJS"
    CODEC_ID_STL = "CODEC_ID_STL"
    CODEC_ID_SUBVIEWER1 = "CODEC_ID_SUBVIEWER1"
    CODEC_ID_VPLAYER = "CODEC_ID_VPLAYER"
    CODEC_ID_TTML = "CODEC_ID_TTML"
    CODEC_ID_TTF = "CODEC_ID_TTF"
    CODEC_ID_BINTEXT = "CODEC_ID_BINTEXT"
    CODEC_ID_XBIN = "CODEC_ID_XBIN"
    CODEC_ID_IDF = "CODEC_ID_IDF"
    CODEC_ID_OTF = "CODEC_ID_OTF"
    CODEC_ID_PROBE = "CODEC_ID_PROBE"
    CODEC_ID_MPEG2TS = "CODEC_ID_MPEG2TS"
    CODEC_ID_MPEG4SYSTEMS = "CODEC_ID_MPEG4SYSTEMS"
    CODEC_ID_FFMETADATA = "CODEC_ID_FFMETADATA"
    CODEC_ID_FFMPEG_OUT_OF_SYNC = "CODEC_ID_FFMPEG_OUT_OF_SYNC"
    CODEC_ID_WRAPPED_AVFRAME = "CODEC_ID_WRAPPED_AVFRAME"
    CODEC_ID_CAMM = "CODEC_ID_CAMM"

    def visit(
        self,
        codec_id_none: typing.Callable[[], T_Result],
        codec_id_mpeg1video: typing.Callable[[], T_Result],
        codec_id_mpeg2video: typing.Callable[[], T_Result],
        codec_id_mpeg2video_xvmc: typing.Callable[[], T_Result],
        codec_id_h261: typing.Callable[[], T_Result],
        codec_id_h263: typing.Callable[[], T_Result],
        codec_id_rv10: typing.Callable[[], T_Result],
        codec_id_rv20: typing.Callable[[], T_Result],
        codec_id_mjpeg: typing.Callable[[], T_Result],
        codec_id_mjpegb: typing.Callable[[], T_Result],
        codec_id_ljpeg: typing.Callable[[], T_Result],
        codec_id_sp5x: typing.Callable[[], T_Result],
        codec_id_jpegls: typing.Callable[[], T_Result],
        codec_id_mpeg4: typing.Callable[[], T_Result],
        codec_id_rawvideo: typing.Callable[[], T_Result],
        codec_id_msmpeg4v1: typing.Callable[[], T_Result],
        codec_id_msmpeg4v2: typing.Callable[[], T_Result],
        codec_id_msmpeg4v3: typing.Callable[[], T_Result],
        codec_id_wmv1: typing.Callable[[], T_Result],
        codec_id_wmv2: typing.Callable[[], T_Result],
        codec_id_h263p: typing.Callable[[], T_Result],
        codec_id_h263i: typing.Callable[[], T_Result],
        codec_id_flv1: typing.Callable[[], T_Result],
        codec_id_svq1: typing.Callable[[], T_Result],
        codec_id_svq3: typing.Callable[[], T_Result],
        codec_id_dvvideo: typing.Callable[[], T_Result],
        codec_id_huffyuv: typing.Callable[[], T_Result],
        codec_id_cyuv: typing.Callable[[], T_Result],
        codec_id_h264: typing.Callable[[], T_Result],
        codec_id_indeo3: typing.Callable[[], T_Result],
        codec_id_vp3: typing.Callable[[], T_Result],
        codec_id_theora: typing.Callable[[], T_Result],
        codec_id_asv1: typing.Callable[[], T_Result],
        codec_id_asv2: typing.Callable[[], T_Result],
        codec_id_ffv1: typing.Callable[[], T_Result],
        codec_id4xm: typing.Callable[[], T_Result],
        codec_id_vcr1: typing.Callable[[], T_Result],
        codec_id_cljr: typing.Callable[[], T_Result],
        codec_id_mdec: typing.Callable[[], T_Result],
        codec_id_roq: typing.Callable[[], T_Result],
        codec_id_interplay_video: typing.Callable[[], T_Result],
        codec_id_xan_wc3: typing.Callable[[], T_Result],
        codec_id_xan_wc4: typing.Callable[[], T_Result],
        codec_id_rpza: typing.Callable[[], T_Result],
        codec_id_cinepak: typing.Callable[[], T_Result],
        codec_id_ws_vqa: typing.Callable[[], T_Result],
        codec_id_msrle: typing.Callable[[], T_Result],
        codec_id_msvideo1: typing.Callable[[], T_Result],
        codec_id_idcin: typing.Callable[[], T_Result],
        codec_id8bps: typing.Callable[[], T_Result],
        codec_id_smc: typing.Callable[[], T_Result],
        codec_id_flic: typing.Callable[[], T_Result],
        codec_id_truemotion1: typing.Callable[[], T_Result],
        codec_id_vmdvideo: typing.Callable[[], T_Result],
        codec_id_mszh: typing.Callable[[], T_Result],
        codec_id_zlib: typing.Callable[[], T_Result],
        codec_id_qtrle: typing.Callable[[], T_Result],
        codec_id_snow: typing.Callable[[], T_Result],
        codec_id_tscc: typing.Callable[[], T_Result],
        codec_id_ulti: typing.Callable[[], T_Result],
        codec_id_qdraw: typing.Callable[[], T_Result],
        codec_id_vixl: typing.Callable[[], T_Result],
        codec_id_qpeg: typing.Callable[[], T_Result],
        codec_id_xvid: typing.Callable[[], T_Result],
        codec_id_png: typing.Callable[[], T_Result],
        codec_id_ppm: typing.Callable[[], T_Result],
        codec_id_pbm: typing.Callable[[], T_Result],
        codec_id_pgm: typing.Callable[[], T_Result],
        codec_id_pgmyuv: typing.Callable[[], T_Result],
        codec_id_pam: typing.Callable[[], T_Result],
        codec_id_ffvhuff: typing.Callable[[], T_Result],
        codec_id_rv30: typing.Callable[[], T_Result],
        codec_id_rv40: typing.Callable[[], T_Result],
        codec_id_vc1: typing.Callable[[], T_Result],
        codec_id_wmv3: typing.Callable[[], T_Result],
        codec_id_loco: typing.Callable[[], T_Result],
        codec_id_wnv1: typing.Callable[[], T_Result],
        codec_id_aasc: typing.Callable[[], T_Result],
        codec_id_indeo2: typing.Callable[[], T_Result],
        codec_id_fraps: typing.Callable[[], T_Result],
        codec_id_truemotion2: typing.Callable[[], T_Result],
        codec_id_bmp: typing.Callable[[], T_Result],
        codec_id_cscd: typing.Callable[[], T_Result],
        codec_id_mmvideo: typing.Callable[[], T_Result],
        codec_id_zmbv: typing.Callable[[], T_Result],
        codec_id_avs: typing.Callable[[], T_Result],
        codec_id_smackvideo: typing.Callable[[], T_Result],
        codec_id_nuv: typing.Callable[[], T_Result],
        codec_id_kmvc: typing.Callable[[], T_Result],
        codec_id_flashsv: typing.Callable[[], T_Result],
        codec_id_cavs: typing.Callable[[], T_Result],
        codec_id_jpeg2000: typing.Callable[[], T_Result],
        codec_id_vmnc: typing.Callable[[], T_Result],
        codec_id_vp5: typing.Callable[[], T_Result],
        codec_id_vp6: typing.Callable[[], T_Result],
        codec_id_vp6f: typing.Callable[[], T_Result],
        codec_id_targa: typing.Callable[[], T_Result],
        codec_id_dsicinvideo: typing.Callable[[], T_Result],
        codec_id_tiertexseqvideo: typing.Callable[[], T_Result],
        codec_id_tiff: typing.Callable[[], T_Result],
        codec_id_gif: typing.Callable[[], T_Result],
        codec_id_ffh264: typing.Callable[[], T_Result],
        codec_id_dxa: typing.Callable[[], T_Result],
        codec_id_dnxhd: typing.Callable[[], T_Result],
        codec_id_thp: typing.Callable[[], T_Result],
        codec_id_sgi: typing.Callable[[], T_Result],
        codec_id_c93: typing.Callable[[], T_Result],
        codec_id_bethsoftvid: typing.Callable[[], T_Result],
        codec_id_ptx: typing.Callable[[], T_Result],
        codec_id_txd: typing.Callable[[], T_Result],
        codec_id_vp6a: typing.Callable[[], T_Result],
        codec_id_amv: typing.Callable[[], T_Result],
        codec_id_vb: typing.Callable[[], T_Result],
        codec_id_pcx: typing.Callable[[], T_Result],
        codec_id_sunrast: typing.Callable[[], T_Result],
        codec_id_indeo4: typing.Callable[[], T_Result],
        codec_id_indeo5: typing.Callable[[], T_Result],
        codec_id_mimic: typing.Callable[[], T_Result],
        codec_id_rl2: typing.Callable[[], T_Result],
        codec_id8svx_exp: typing.Callable[[], T_Result],
        codec_id8svx_fib: typing.Callable[[], T_Result],
        codec_id_escape124: typing.Callable[[], T_Result],
        codec_id_dirac: typing.Callable[[], T_Result],
        codec_id_bfi: typing.Callable[[], T_Result],
        codec_id_cmv: typing.Callable[[], T_Result],
        codec_id_motionpixels: typing.Callable[[], T_Result],
        codec_id_tgv: typing.Callable[[], T_Result],
        codec_id_tgq: typing.Callable[[], T_Result],
        codec_id_tqi: typing.Callable[[], T_Result],
        codec_id_aura: typing.Callable[[], T_Result],
        codec_id_aura2: typing.Callable[[], T_Result],
        codec_id_v210x: typing.Callable[[], T_Result],
        codec_id_tmv: typing.Callable[[], T_Result],
        codec_id_v210: typing.Callable[[], T_Result],
        codec_id_dpx: typing.Callable[[], T_Result],
        codec_id_mad: typing.Callable[[], T_Result],
        codec_id_frwu: typing.Callable[[], T_Result],
        codec_id_vp8: typing.Callable[[], T_Result],
        codec_id_apple_prores_nq: typing.Callable[[], T_Result],
        codec_id_apple_prores_hq: typing.Callable[[], T_Result],
        codec_id_flashsv2: typing.Callable[[], T_Result],
        codec_id_cdgraphics: typing.Callable[[], T_Result],
        codec_id_r210: typing.Callable[[], T_Result],
        codec_id_anm: typing.Callable[[], T_Result],
        codec_id_binkvideo: typing.Callable[[], T_Result],
        codec_id_iff_ilbm: typing.Callable[[], T_Result],
        codec_id_iff_byterun1: typing.Callable[[], T_Result],
        codec_id_kgv1: typing.Callable[[], T_Result],
        codec_id_yop: typing.Callable[[], T_Result],
        codec_id_pictor: typing.Callable[[], T_Result],
        codec_id_apple_prores_lt: typing.Callable[[], T_Result],
        codec_id_apple_prores_proxy: typing.Callable[[], T_Result],
        codec_id_apple_prores4444: typing.Callable[[], T_Result],
        codec_id_apple_pixlet: typing.Callable[[], T_Result],
        codec_id_g2m: typing.Callable[[], T_Result],
        codec_id_prores: typing.Callable[[], T_Result],
        codec_id_ansi: typing.Callable[[], T_Result],
        codec_id_a64multi: typing.Callable[[], T_Result],
        codec_id_a64multi5: typing.Callable[[], T_Result],
        codec_id_r10k: typing.Callable[[], T_Result],
        codec_id_mxpeg: typing.Callable[[], T_Result],
        codec_id_lagarith: typing.Callable[[], T_Result],
        codec_id_jv: typing.Callable[[], T_Result],
        codec_id_dfa: typing.Callable[[], T_Result],
        codec_id_wmv3image: typing.Callable[[], T_Result],
        codec_id_vc1image: typing.Callable[[], T_Result],
        codec_id_utvideo: typing.Callable[[], T_Result],
        codec_id_bmv_video: typing.Callable[[], T_Result],
        codec_id_vble: typing.Callable[[], T_Result],
        codec_id_dxtory: typing.Callable[[], T_Result],
        codec_id_v410: typing.Callable[[], T_Result],
        codec_id_xwd: typing.Callable[[], T_Result],
        codec_id_cdxl: typing.Callable[[], T_Result],
        codec_id_xbm: typing.Callable[[], T_Result],
        codec_id_zerocodec: typing.Callable[[], T_Result],
        codec_id_mss1: typing.Callable[[], T_Result],
        codec_id_msa1: typing.Callable[[], T_Result],
        codec_id_tscc2: typing.Callable[[], T_Result],
        codec_id_mts2: typing.Callable[[], T_Result],
        codec_id_cllc: typing.Callable[[], T_Result],
        codec_id_mss2: typing.Callable[[], T_Result],
        codec_id_y41p: typing.Callable[[], T_Result],
        codec_id_escape130: typing.Callable[[], T_Result],
        codec_id_exr: typing.Callable[[], T_Result],
        codec_id_avrp: typing.Callable[[], T_Result],
        codec_id_avui: typing.Callable[[], T_Result],
        codec_id_ayuv: typing.Callable[[], T_Result],
        codec_id_v308: typing.Callable[[], T_Result],
        codec_id_v408: typing.Callable[[], T_Result],
        codec_id_yuv4: typing.Callable[[], T_Result],
        codec_id_sanm: typing.Callable[[], T_Result],
        codec_id_paf_video: typing.Callable[[], T_Result],
        codec_id_avrn: typing.Callable[[], T_Result],
        codec_id_cpia: typing.Callable[[], T_Result],
        codec_id_vp9: typing.Callable[[], T_Result],
        codec_id_h265: typing.Callable[[], T_Result],
        codec_id_cfhd: typing.Callable[[], T_Result],
        codec_id_av1: typing.Callable[[], T_Result],
        codec_id_aic: typing.Callable[[], T_Result],
        codec_id_alias_pix: typing.Callable[[], T_Result],
        codec_id_apng: typing.Callable[[], T_Result],
        codec_id_brender_pix: typing.Callable[[], T_Result],
        codec_id_clearvideo: typing.Callable[[], T_Result],
        codec_id_dds: typing.Callable[[], T_Result],
        codec_id_dxv: typing.Callable[[], T_Result],
        codec_id_fic: typing.Callable[[], T_Result],
        codec_id_fits: typing.Callable[[], T_Result],
        codec_id_fmvc: typing.Callable[[], T_Result],
        codec_id_gdv: typing.Callable[[], T_Result],
        codec_id_hap: typing.Callable[[], T_Result],
        codec_id_hnm4video: typing.Callable[[], T_Result],
        codec_id_hq_hqa: typing.Callable[[], T_Result],
        codec_id_hqx: typing.Callable[[], T_Result],
        codec_id_m101: typing.Callable[[], T_Result],
        codec_id_magicyuv: typing.Callable[[], T_Result],
        codec_id_mscc: typing.Callable[[], T_Result],
        codec_id_mvc1: typing.Callable[[], T_Result],
        codec_id_mvc2: typing.Callable[[], T_Result],
        codec_id_pixlet: typing.Callable[[], T_Result],
        codec_id_psd: typing.Callable[[], T_Result],
        codec_id_rscc: typing.Callable[[], T_Result],
        codec_id_scpr: typing.Callable[[], T_Result],
        codec_id_screenpresso: typing.Callable[[], T_Result],
        codec_id_sgirle: typing.Callable[[], T_Result],
        codec_id_sheervideo: typing.Callable[[], T_Result],
        codec_id_smvjpeg: typing.Callable[[], T_Result],
        codec_id_speedhq: typing.Callable[[], T_Result],
        codec_id_srgc: typing.Callable[[], T_Result],
        codec_id_targa_y216: typing.Callable[[], T_Result],
        codec_id_tdsc: typing.Callable[[], T_Result],
        codec_id_truemotion2rt: typing.Callable[[], T_Result],
        codec_id_vp7: typing.Callable[[], T_Result],
        codec_id_bitpacked: typing.Callable[[], T_Result],
        codec_id_webp: typing.Callable[[], T_Result],
        codec_id_xface: typing.Callable[[], T_Result],
        codec_id_xpm: typing.Callable[[], T_Result],
        codec_id_ylc: typing.Callable[[], T_Result],
        codec_id012v: typing.Callable[[], T_Result],
        codec_id_avs2: typing.Callable[[], T_Result],
        codec_id_imm4: typing.Callable[[], T_Result],
        codec_id_mwsc: typing.Callable[[], T_Result],
        codec_id_prosumer: typing.Callable[[], T_Result],
        codec_id_rasc: typing.Callable[[], T_Result],
        codec_id_wcmv: typing.Callable[[], T_Result],
        codec_id_unknown: typing.Callable[[], T_Result],
        codec_id_pcm_s16le: typing.Callable[[], T_Result],
        codec_id_pcm_s16be: typing.Callable[[], T_Result],
        codec_id_pcm_u16le: typing.Callable[[], T_Result],
        codec_id_pcm_u16be: typing.Callable[[], T_Result],
        codec_id_pcm_s8: typing.Callable[[], T_Result],
        codec_id_pcm_u8: typing.Callable[[], T_Result],
        codec_id_pcm_mulaw: typing.Callable[[], T_Result],
        codec_id_pcm_alaw: typing.Callable[[], T_Result],
        codec_id_pcm_s32le: typing.Callable[[], T_Result],
        codec_id_pcm_s32be: typing.Callable[[], T_Result],
        codec_id_pcm_u32le: typing.Callable[[], T_Result],
        codec_id_pcm_u32be: typing.Callable[[], T_Result],
        codec_id_pcm_s24le: typing.Callable[[], T_Result],
        codec_id_pcm_s24be: typing.Callable[[], T_Result],
        codec_id_pcm_u24le: typing.Callable[[], T_Result],
        codec_id_pcm_u24be: typing.Callable[[], T_Result],
        codec_id_pcm_s24daud: typing.Callable[[], T_Result],
        codec_id_pcm_zork: typing.Callable[[], T_Result],
        codec_id_pcm_s16le_planar: typing.Callable[[], T_Result],
        codec_id_pcm_dvd: typing.Callable[[], T_Result],
        codec_id_pcm_f32be: typing.Callable[[], T_Result],
        codec_id_pcm_f32le: typing.Callable[[], T_Result],
        codec_id_pcm_f64be: typing.Callable[[], T_Result],
        codec_id_pcm_f64le: typing.Callable[[], T_Result],
        codec_id_pcm_bluray: typing.Callable[[], T_Result],
        codec_id_pcm_lxf: typing.Callable[[], T_Result],
        codec_id_s302m: typing.Callable[[], T_Result],
        codec_id_pcm_s8planar: typing.Callable[[], T_Result],
        codec_id_pcm_s24le_planar: typing.Callable[[], T_Result],
        codec_id_pcm_s32le_planar: typing.Callable[[], T_Result],
        codec_id_pcm_s16be_planar: typing.Callable[[], T_Result],
        codec_id_pcm_s64le: typing.Callable[[], T_Result],
        codec_id_pcm_s64be: typing.Callable[[], T_Result],
        codec_id_pcm_f16le: typing.Callable[[], T_Result],
        codec_id_pcm_f24le: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_qt: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_wav: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_dk3: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_dk4: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_ws: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_smjpeg: typing.Callable[[], T_Result],
        codec_id_adpcm_ms: typing.Callable[[], T_Result],
        codec_id_adpcm4xm: typing.Callable[[], T_Result],
        codec_id_adpcm_xa: typing.Callable[[], T_Result],
        codec_id_adpcm_adx: typing.Callable[[], T_Result],
        codec_id_adpcm_ea: typing.Callable[[], T_Result],
        codec_id_adpcm_g726: typing.Callable[[], T_Result],
        codec_id_adpcm_ct: typing.Callable[[], T_Result],
        codec_id_adpcm_swf: typing.Callable[[], T_Result],
        codec_id_adpcm_yamaha: typing.Callable[[], T_Result],
        codec_id_adpcm_sbpro4: typing.Callable[[], T_Result],
        codec_id_adpcm_sbpro3: typing.Callable[[], T_Result],
        codec_id_adpcm_sbpro2: typing.Callable[[], T_Result],
        codec_id_adpcm_thp: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_amv: typing.Callable[[], T_Result],
        codec_id_adpcm_ea_r1: typing.Callable[[], T_Result],
        codec_id_adpcm_ea_r3: typing.Callable[[], T_Result],
        codec_id_adpcm_ea_r2: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_ea_sead: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_ea_eacs: typing.Callable[[], T_Result],
        codec_id_adpcm_ea_xas: typing.Callable[[], T_Result],
        codec_id_adpcm_ea_maxis_xa: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_iss: typing.Callable[[], T_Result],
        codec_id_adpcm_g722: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_apc: typing.Callable[[], T_Result],
        codec_id_vima: typing.Callable[[], T_Result],
        codec_id_adpcm_afc: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_oki: typing.Callable[[], T_Result],
        codec_id_adpcm_dtk: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_rad: typing.Callable[[], T_Result],
        codec_id_adpcm_g726le: typing.Callable[[], T_Result],
        codec_id_adpcm_thp_le: typing.Callable[[], T_Result],
        codec_id_adpcm_psx: typing.Callable[[], T_Result],
        codec_id_adpcm_aica: typing.Callable[[], T_Result],
        codec_id_adpcm_ima_dat4: typing.Callable[[], T_Result],
        codec_id_adpcm_mtaf: typing.Callable[[], T_Result],
        codec_id_adpcm_vima: typing.Callable[[], T_Result],
        codec_id_amr_nb: typing.Callable[[], T_Result],
        codec_id_amr_wb: typing.Callable[[], T_Result],
        codec_id_ra144: typing.Callable[[], T_Result],
        codec_id_ra288: typing.Callable[[], T_Result],
        codec_id_roq_dpcm: typing.Callable[[], T_Result],
        codec_id_interplay_dpcm: typing.Callable[[], T_Result],
        codec_id_xan_dpcm: typing.Callable[[], T_Result],
        codec_id_sol_dpcm: typing.Callable[[], T_Result],
        codec_id_gremlin_dpcm: typing.Callable[[], T_Result],
        codec_id_sdx2dpcm: typing.Callable[[], T_Result],
        codec_id_mp2: typing.Callable[[], T_Result],
        codec_id_mp3: typing.Callable[[], T_Result],
        codec_id_aac: typing.Callable[[], T_Result],
        codec_id_mpeg4aac_deprecated: typing.Callable[[], T_Result],
        codec_id_ac3: typing.Callable[[], T_Result],
        codec_id_dts: typing.Callable[[], T_Result],
        codec_id_vorbis: typing.Callable[[], T_Result],
        codec_id_dvaudio: typing.Callable[[], T_Result],
        codec_id_wmav1: typing.Callable[[], T_Result],
        codec_id_wmav2: typing.Callable[[], T_Result],
        codec_id_mace3: typing.Callable[[], T_Result],
        codec_id_mace6: typing.Callable[[], T_Result],
        codec_id_vmdaudio: typing.Callable[[], T_Result],
        codec_id_sonic: typing.Callable[[], T_Result],
        codec_id_sonic_ls: typing.Callable[[], T_Result],
        codec_id_flac: typing.Callable[[], T_Result],
        codec_id_mp3adu: typing.Callable[[], T_Result],
        codec_id_mp3on4: typing.Callable[[], T_Result],
        codec_id_shorten: typing.Callable[[], T_Result],
        codec_id_alac: typing.Callable[[], T_Result],
        codec_id_westwood_snd1: typing.Callable[[], T_Result],
        codec_id_gsm: typing.Callable[[], T_Result],
        codec_id_qdm2: typing.Callable[[], T_Result],
        codec_id_cook: typing.Callable[[], T_Result],
        codec_id_truespeech: typing.Callable[[], T_Result],
        codec_id_tta: typing.Callable[[], T_Result],
        codec_id_smackaudio: typing.Callable[[], T_Result],
        codec_id_qcelp: typing.Callable[[], T_Result],
        codec_id_wavpack: typing.Callable[[], T_Result],
        codec_id_dsicinaudio: typing.Callable[[], T_Result],
        codec_id_asao: typing.Callable[[], T_Result],
        codec_id_nellymoser: typing.Callable[[], T_Result],
        codec_id_wmavoice: typing.Callable[[], T_Result],
        codec_id_wmapro: typing.Callable[[], T_Result],
        codec_id_wmalossless: typing.Callable[[], T_Result],
        codec_id_imc: typing.Callable[[], T_Result],
        codec_id_musepack7: typing.Callable[[], T_Result],
        codec_id_mlp: typing.Callable[[], T_Result],
        codec_id_gsm_ms: typing.Callable[[], T_Result],
        codec_id_atrac3: typing.Callable[[], T_Result],
        codec_id_voxware: typing.Callable[[], T_Result],
        codec_id_ape: typing.Callable[[], T_Result],
        codec_id_musepack8: typing.Callable[[], T_Result],
        codec_id_speex: typing.Callable[[], T_Result],
        codec_id_atrac3p: typing.Callable[[], T_Result],
        codec_id_eac3: typing.Callable[[], T_Result],
        codec_id_sipr: typing.Callable[[], T_Result],
        codec_id_mp1: typing.Callable[[], T_Result],
        codec_id_twinvq: typing.Callable[[], T_Result],
        codec_id_truehd: typing.Callable[[], T_Result],
        codec_id_mp4als: typing.Callable[[], T_Result],
        codec_id_atrac1: typing.Callable[[], T_Result],
        codec_id_binkaudio_rdft: typing.Callable[[], T_Result],
        codec_id_binkaudio_dct: typing.Callable[[], T_Result],
        codec_id_aac_latm: typing.Callable[[], T_Result],
        codec_id_qdmc: typing.Callable[[], T_Result],
        codec_id_celt: typing.Callable[[], T_Result],
        codec_id_g7231: typing.Callable[[], T_Result],
        codec_id_g729: typing.Callable[[], T_Result],
        codec_id_bmv_audio: typing.Callable[[], T_Result],
        codec_id_ralf: typing.Callable[[], T_Result],
        codec_id_iac: typing.Callable[[], T_Result],
        codec_id_ilbc: typing.Callable[[], T_Result],
        codec_id_ffwavesynth: typing.Callable[[], T_Result],
        codec_id8svx_raw: typing.Callable[[], T_Result],
        codec_id_paf_audio: typing.Callable[[], T_Result],
        codec_id_opus: typing.Callable[[], T_Result],
        codec_id_atrac3al: typing.Callable[[], T_Result],
        codec_id_atrac3pal: typing.Callable[[], T_Result],
        codec_id_dolby_e: typing.Callable[[], T_Result],
        codec_id_dsd_lsbf: typing.Callable[[], T_Result],
        codec_id_dsd_msbf: typing.Callable[[], T_Result],
        codec_id_dsd_lsbf_planar: typing.Callable[[], T_Result],
        codec_id_dsd_msbf_planar: typing.Callable[[], T_Result],
        codec_id_dss_sp: typing.Callable[[], T_Result],
        codec_id_dst: typing.Callable[[], T_Result],
        codec_id_evrc: typing.Callable[[], T_Result],
        codec_id_interplay_acm: typing.Callable[[], T_Result],
        codec_id_metasound: typing.Callable[[], T_Result],
        codec_id_on2avc: typing.Callable[[], T_Result],
        codec_id_tak: typing.Callable[[], T_Result],
        codec_id_xma1: typing.Callable[[], T_Result],
        codec_id_xma2: typing.Callable[[], T_Result],
        codec_id_comfort_noise: typing.Callable[[], T_Result],
        codec_id_aptx: typing.Callable[[], T_Result],
        codec_id_aptx_hd: typing.Callable[[], T_Result],
        codec_id_sbc: typing.Callable[[], T_Result],
        codec_id_atrac9: typing.Callable[[], T_Result],
        codec_id_codec2: typing.Callable[[], T_Result],
        codec_id_oggtheora_deprecated: typing.Callable[[], T_Result],
        codec_id_dvd_subtitle: typing.Callable[[], T_Result],
        codec_id_dvb_subtitle: typing.Callable[[], T_Result],
        codec_id_text: typing.Callable[[], T_Result],
        codec_id_xsub: typing.Callable[[], T_Result],
        codec_id_ssa: typing.Callable[[], T_Result],
        codec_id_mov_text: typing.Callable[[], T_Result],
        codec_id_hdmv_pgs_subtitle: typing.Callable[[], T_Result],
        codec_id_dvb_teletext: typing.Callable[[], T_Result],
        codec_id_srt: typing.Callable[[], T_Result],
        codec_id_microdvd: typing.Callable[[], T_Result],
        codec_id_eia608: typing.Callable[[], T_Result],
        codec_id_jacosub: typing.Callable[[], T_Result],
        codec_id_sami: typing.Callable[[], T_Result],
        codec_id_realtext: typing.Callable[[], T_Result],
        codec_id_subviewer: typing.Callable[[], T_Result],
        codec_id_subrip: typing.Callable[[], T_Result],
        codec_id_webvtt: typing.Callable[[], T_Result],
        codec_id_ass: typing.Callable[[], T_Result],
        codec_id_mpl2: typing.Callable[[], T_Result],
        codec_id_pjs: typing.Callable[[], T_Result],
        codec_id_stl: typing.Callable[[], T_Result],
        codec_id_subviewer1: typing.Callable[[], T_Result],
        codec_id_vplayer: typing.Callable[[], T_Result],
        codec_id_ttml: typing.Callable[[], T_Result],
        codec_id_ttf: typing.Callable[[], T_Result],
        codec_id_bintext: typing.Callable[[], T_Result],
        codec_id_xbin: typing.Callable[[], T_Result],
        codec_id_idf: typing.Callable[[], T_Result],
        codec_id_otf: typing.Callable[[], T_Result],
        codec_id_probe: typing.Callable[[], T_Result],
        codec_id_mpeg2ts: typing.Callable[[], T_Result],
        codec_id_mpeg4systems: typing.Callable[[], T_Result],
        codec_id_ffmetadata: typing.Callable[[], T_Result],
        codec_id_ffmpeg_out_of_sync: typing.Callable[[], T_Result],
        codec_id_wrapped_avframe: typing.Callable[[], T_Result],
        codec_id_camm: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_NONE:
            return codec_id_none()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MPEG1VIDEO:
            return codec_id_mpeg1video()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MPEG2VIDEO:
            return codec_id_mpeg2video()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MPEG2VIDEO_XVMC:
            return codec_id_mpeg2video_xvmc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_H261:
            return codec_id_h261()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_H263:
            return codec_id_h263()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RV10:
            return codec_id_rv10()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RV20:
            return codec_id_rv20()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MJPEG:
            return codec_id_mjpeg()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MJPEGB:
            return codec_id_mjpegb()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_LJPEG:
            return codec_id_ljpeg()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SP5X:
            return codec_id_sp5x()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_JPEGLS:
            return codec_id_jpegls()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MPEG4:
            return codec_id_mpeg4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RAWVIDEO:
            return codec_id_rawvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSMPEG4V1:
            return codec_id_msmpeg4v1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSMPEG4V2:
            return codec_id_msmpeg4v2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSMPEG4V3:
            return codec_id_msmpeg4v3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMV1:
            return codec_id_wmv1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMV2:
            return codec_id_wmv2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_H263P:
            return codec_id_h263p()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_H263I:
            return codec_id_h263i()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FLV1:
            return codec_id_flv1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SVQ1:
            return codec_id_svq1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SVQ3:
            return codec_id_svq3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DVVIDEO:
            return codec_id_dvvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_HUFFYUV:
            return codec_id_huffyuv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CYUV:
            return codec_id_cyuv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_H264:
            return codec_id_h264()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_INDEO3:
            return codec_id_indeo3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VP3:
            return codec_id_vp3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_THEORA:
            return codec_id_theora()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ASV1:
            return codec_id_asv1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ASV2:
            return codec_id_asv2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FFV1:
            return codec_id_ffv1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID4XM:
            return codec_id4xm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VCR1:
            return codec_id_vcr1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CLJR:
            return codec_id_cljr()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MDEC:
            return codec_id_mdec()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ROQ:
            return codec_id_roq()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_INTERPLAY_VIDEO:
            return codec_id_interplay_video()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XAN_WC3:
            return codec_id_xan_wc3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XAN_WC4:
            return codec_id_xan_wc4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RPZA:
            return codec_id_rpza()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CINEPAK:
            return codec_id_cinepak()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WS_VQA:
            return codec_id_ws_vqa()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSRLE:
            return codec_id_msrle()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSVIDEO1:
            return codec_id_msvideo1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_IDCIN:
            return codec_id_idcin()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID8BPS:
            return codec_id8bps()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SMC:
            return codec_id_smc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FLIC:
            return codec_id_flic()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TRUEMOTION1:
            return codec_id_truemotion1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VMDVIDEO:
            return codec_id_vmdvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSZH:
            return codec_id_mszh()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ZLIB:
            return codec_id_zlib()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_QTRLE:
            return codec_id_qtrle()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SNOW:
            return codec_id_snow()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TSCC:
            return codec_id_tscc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ULTI:
            return codec_id_ulti()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_QDRAW:
            return codec_id_qdraw()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VIXL:
            return codec_id_vixl()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_QPEG:
            return codec_id_qpeg()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XVID:
            return codec_id_xvid()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PNG:
            return codec_id_png()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PPM:
            return codec_id_ppm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PBM:
            return codec_id_pbm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PGM:
            return codec_id_pgm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PGMYUV:
            return codec_id_pgmyuv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PAM:
            return codec_id_pam()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FFVHUFF:
            return codec_id_ffvhuff()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RV30:
            return codec_id_rv30()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RV40:
            return codec_id_rv40()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VC1:
            return codec_id_vc1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMV3:
            return codec_id_wmv3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_LOCO:
            return codec_id_loco()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WNV1:
            return codec_id_wnv1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AASC:
            return codec_id_aasc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_INDEO2:
            return codec_id_indeo2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FRAPS:
            return codec_id_fraps()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TRUEMOTION2:
            return codec_id_truemotion2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BMP:
            return codec_id_bmp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CSCD:
            return codec_id_cscd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MMVIDEO:
            return codec_id_mmvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ZMBV:
            return codec_id_zmbv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AVS:
            return codec_id_avs()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SMACKVIDEO:
            return codec_id_smackvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_NUV:
            return codec_id_nuv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_KMVC:
            return codec_id_kmvc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FLASHSV:
            return codec_id_flashsv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CAVS:
            return codec_id_cavs()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_JPEG2000:
            return codec_id_jpeg2000()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VMNC:
            return codec_id_vmnc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VP5:
            return codec_id_vp5()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VP6:
            return codec_id_vp6()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VP6F:
            return codec_id_vp6f()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TARGA:
            return codec_id_targa()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DSICINVIDEO:
            return codec_id_dsicinvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TIERTEXSEQVIDEO:
            return codec_id_tiertexseqvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TIFF:
            return codec_id_tiff()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_GIF:
            return codec_id_gif()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FFH264:
            return codec_id_ffh264()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DXA:
            return codec_id_dxa()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DNXHD:
            return codec_id_dnxhd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_THP:
            return codec_id_thp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SGI:
            return codec_id_sgi()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_C93:
            return codec_id_c93()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BETHSOFTVID:
            return codec_id_bethsoftvid()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PTX:
            return codec_id_ptx()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TXD:
            return codec_id_txd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VP6A:
            return codec_id_vp6a()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AMV:
            return codec_id_amv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VB:
            return codec_id_vb()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCX:
            return codec_id_pcx()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SUNRAST:
            return codec_id_sunrast()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_INDEO4:
            return codec_id_indeo4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_INDEO5:
            return codec_id_indeo5()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MIMIC:
            return codec_id_mimic()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RL2:
            return codec_id_rl2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID8SVX_EXP:
            return codec_id8svx_exp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID8SVX_FIB:
            return codec_id8svx_fib()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ESCAPE124:
            return codec_id_escape124()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DIRAC:
            return codec_id_dirac()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BFI:
            return codec_id_bfi()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CMV:
            return codec_id_cmv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MOTIONPIXELS:
            return codec_id_motionpixels()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TGV:
            return codec_id_tgv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TGQ:
            return codec_id_tgq()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TQI:
            return codec_id_tqi()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AURA:
            return codec_id_aura()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AURA2:
            return codec_id_aura2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_V210X:
            return codec_id_v210x()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TMV:
            return codec_id_tmv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_V210:
            return codec_id_v210()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DPX:
            return codec_id_dpx()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MAD:
            return codec_id_mad()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FRWU:
            return codec_id_frwu()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VP8:
            return codec_id_vp8()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APPLE_PRORES_NQ:
            return codec_id_apple_prores_nq()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APPLE_PRORES_HQ:
            return codec_id_apple_prores_hq()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FLASHSV2:
            return codec_id_flashsv2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CDGRAPHICS:
            return codec_id_cdgraphics()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_R210:
            return codec_id_r210()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ANM:
            return codec_id_anm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BINKVIDEO:
            return codec_id_binkvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_IFF_ILBM:
            return codec_id_iff_ilbm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_IFF_BYTERUN1:
            return codec_id_iff_byterun1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_KGV1:
            return codec_id_kgv1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_YOP:
            return codec_id_yop()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PICTOR:
            return codec_id_pictor()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APPLE_PRORES_LT:
            return codec_id_apple_prores_lt()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APPLE_PRORES_PROXY:
            return codec_id_apple_prores_proxy()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APPLE_PRORES4444:
            return codec_id_apple_prores4444()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APPLE_PIXLET:
            return codec_id_apple_pixlet()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_G2M:
            return codec_id_g2m()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PRORES:
            return codec_id_prores()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ANSI:
            return codec_id_ansi()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_A64MULTI:
            return codec_id_a64multi()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_A64MULTI5:
            return codec_id_a64multi5()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_R10K:
            return codec_id_r10k()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MXPEG:
            return codec_id_mxpeg()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_LAGARITH:
            return codec_id_lagarith()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_JV:
            return codec_id_jv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DFA:
            return codec_id_dfa()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMV3IMAGE:
            return codec_id_wmv3image()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VC1IMAGE:
            return codec_id_vc1image()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_UTVIDEO:
            return codec_id_utvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BMV_VIDEO:
            return codec_id_bmv_video()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VBLE:
            return codec_id_vble()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DXTORY:
            return codec_id_dxtory()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_V410:
            return codec_id_v410()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XWD:
            return codec_id_xwd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CDXL:
            return codec_id_cdxl()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XBM:
            return codec_id_xbm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ZEROCODEC:
            return codec_id_zerocodec()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSS1:
            return codec_id_mss1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSA1:
            return codec_id_msa1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TSCC2:
            return codec_id_tscc2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MTS2:
            return codec_id_mts2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CLLC:
            return codec_id_cllc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSS2:
            return codec_id_mss2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_Y41P:
            return codec_id_y41p()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ESCAPE130:
            return codec_id_escape130()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_EXR:
            return codec_id_exr()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AVRP:
            return codec_id_avrp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AVUI:
            return codec_id_avui()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AYUV:
            return codec_id_ayuv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_V308:
            return codec_id_v308()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_V408:
            return codec_id_v408()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_YUV4:
            return codec_id_yuv4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SANM:
            return codec_id_sanm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PAF_VIDEO:
            return codec_id_paf_video()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AVRN:
            return codec_id_avrn()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CPIA:
            return codec_id_cpia()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VP9:
            return codec_id_vp9()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_H265:
            return codec_id_h265()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CFHD:
            return codec_id_cfhd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AV1:
            return codec_id_av1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AIC:
            return codec_id_aic()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ALIAS_PIX:
            return codec_id_alias_pix()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APNG:
            return codec_id_apng()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BRENDER_PIX:
            return codec_id_brender_pix()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CLEARVIDEO:
            return codec_id_clearvideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DDS:
            return codec_id_dds()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DXV:
            return codec_id_dxv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FIC:
            return codec_id_fic()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FITS:
            return codec_id_fits()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FMVC:
            return codec_id_fmvc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_GDV:
            return codec_id_gdv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_HAP:
            return codec_id_hap()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_HNM4VIDEO:
            return codec_id_hnm4video()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_HQ_HQA:
            return codec_id_hq_hqa()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_HQX:
            return codec_id_hqx()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_M101:
            return codec_id_m101()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MAGICYUV:
            return codec_id_magicyuv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MSCC:
            return codec_id_mscc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MVC1:
            return codec_id_mvc1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MVC2:
            return codec_id_mvc2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PIXLET:
            return codec_id_pixlet()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PSD:
            return codec_id_psd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RSCC:
            return codec_id_rscc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SCPR:
            return codec_id_scpr()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SCREENPRESSO:
            return codec_id_screenpresso()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SGIRLE:
            return codec_id_sgirle()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SHEERVIDEO:
            return codec_id_sheervideo()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SMVJPEG:
            return codec_id_smvjpeg()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SPEEDHQ:
            return codec_id_speedhq()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SRGC:
            return codec_id_srgc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TARGA_Y216:
            return codec_id_targa_y216()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TDSC:
            return codec_id_tdsc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TRUEMOTION2RT:
            return codec_id_truemotion2rt()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VP7:
            return codec_id_vp7()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BITPACKED:
            return codec_id_bitpacked()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WEBP:
            return codec_id_webp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XFACE:
            return codec_id_xface()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XPM:
            return codec_id_xpm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_YLC:
            return codec_id_ylc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID012V:
            return codec_id012v()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AVS2:
            return codec_id_avs2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_IMM4:
            return codec_id_imm4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MWSC:
            return codec_id_mwsc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PROSUMER:
            return codec_id_prosumer()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RASC:
            return codec_id_rasc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WCMV:
            return codec_id_wcmv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_UNKNOWN:
            return codec_id_unknown()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S16LE:
            return codec_id_pcm_s16le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S16BE:
            return codec_id_pcm_s16be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_U16LE:
            return codec_id_pcm_u16le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_U16BE:
            return codec_id_pcm_u16be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S8:
            return codec_id_pcm_s8()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_U8:
            return codec_id_pcm_u8()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_MULAW:
            return codec_id_pcm_mulaw()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_ALAW:
            return codec_id_pcm_alaw()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S32LE:
            return codec_id_pcm_s32le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S32BE:
            return codec_id_pcm_s32be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_U32LE:
            return codec_id_pcm_u32le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_U32BE:
            return codec_id_pcm_u32be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S24LE:
            return codec_id_pcm_s24le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S24BE:
            return codec_id_pcm_s24be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_U24LE:
            return codec_id_pcm_u24le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_U24BE:
            return codec_id_pcm_u24be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S24DAUD:
            return codec_id_pcm_s24daud()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_ZORK:
            return codec_id_pcm_zork()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S16LE_PLANAR:
            return codec_id_pcm_s16le_planar()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_DVD:
            return codec_id_pcm_dvd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_F32BE:
            return codec_id_pcm_f32be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_F32LE:
            return codec_id_pcm_f32le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_F64BE:
            return codec_id_pcm_f64be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_F64LE:
            return codec_id_pcm_f64le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_BLURAY:
            return codec_id_pcm_bluray()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_LXF:
            return codec_id_pcm_lxf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_S302M:
            return codec_id_s302m()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S8PLANAR:
            return codec_id_pcm_s8planar()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S24LE_PLANAR:
            return codec_id_pcm_s24le_planar()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S32LE_PLANAR:
            return codec_id_pcm_s32le_planar()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S16BE_PLANAR:
            return codec_id_pcm_s16be_planar()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S64LE:
            return codec_id_pcm_s64le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_S64BE:
            return codec_id_pcm_s64be()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_F16LE:
            return codec_id_pcm_f16le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PCM_F24LE:
            return codec_id_pcm_f24le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_QT:
            return codec_id_adpcm_ima_qt()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_WAV:
            return codec_id_adpcm_ima_wav()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_DK3:
            return codec_id_adpcm_ima_dk3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_DK4:
            return codec_id_adpcm_ima_dk4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_WS:
            return codec_id_adpcm_ima_ws()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_SMJPEG:
            return codec_id_adpcm_ima_smjpeg()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_MS:
            return codec_id_adpcm_ms()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM4XM:
            return codec_id_adpcm4xm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_XA:
            return codec_id_adpcm_xa()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_ADX:
            return codec_id_adpcm_adx()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_EA:
            return codec_id_adpcm_ea()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_G726:
            return codec_id_adpcm_g726()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_CT:
            return codec_id_adpcm_ct()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_SWF:
            return codec_id_adpcm_swf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_YAMAHA:
            return codec_id_adpcm_yamaha()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_SBPRO4:
            return codec_id_adpcm_sbpro4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_SBPRO3:
            return codec_id_adpcm_sbpro3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_SBPRO2:
            return codec_id_adpcm_sbpro2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_THP:
            return codec_id_adpcm_thp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_AMV:
            return codec_id_adpcm_ima_amv()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_EA_R1:
            return codec_id_adpcm_ea_r1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_EA_R3:
            return codec_id_adpcm_ea_r3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_EA_R2:
            return codec_id_adpcm_ea_r2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_EA_SEAD:
            return codec_id_adpcm_ima_ea_sead()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_EA_EACS:
            return codec_id_adpcm_ima_ea_eacs()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_EA_XAS:
            return codec_id_adpcm_ea_xas()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_EA_MAXIS_XA:
            return codec_id_adpcm_ea_maxis_xa()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_ISS:
            return codec_id_adpcm_ima_iss()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_G722:
            return codec_id_adpcm_g722()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_APC:
            return codec_id_adpcm_ima_apc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VIMA:
            return codec_id_vima()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_AFC:
            return codec_id_adpcm_afc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_OKI:
            return codec_id_adpcm_ima_oki()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_DTK:
            return codec_id_adpcm_dtk()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_RAD:
            return codec_id_adpcm_ima_rad()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_G726LE:
            return codec_id_adpcm_g726le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_THP_LE:
            return codec_id_adpcm_thp_le()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_PSX:
            return codec_id_adpcm_psx()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_AICA:
            return codec_id_adpcm_aica()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_IMA_DAT4:
            return codec_id_adpcm_ima_dat4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_MTAF:
            return codec_id_adpcm_mtaf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ADPCM_VIMA:
            return codec_id_adpcm_vima()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AMR_NB:
            return codec_id_amr_nb()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AMR_WB:
            return codec_id_amr_wb()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RA144:
            return codec_id_ra144()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RA288:
            return codec_id_ra288()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ROQ_DPCM:
            return codec_id_roq_dpcm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_INTERPLAY_DPCM:
            return codec_id_interplay_dpcm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XAN_DPCM:
            return codec_id_xan_dpcm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SOL_DPCM:
            return codec_id_sol_dpcm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_GREMLIN_DPCM:
            return codec_id_gremlin_dpcm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SDX2DPCM:
            return codec_id_sdx2dpcm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MP2:
            return codec_id_mp2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MP3:
            return codec_id_mp3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AAC:
            return codec_id_aac()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MPEG4AAC_DEPRECATED:
            return codec_id_mpeg4aac_deprecated()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AC3:
            return codec_id_ac3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DTS:
            return codec_id_dts()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VORBIS:
            return codec_id_vorbis()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DVAUDIO:
            return codec_id_dvaudio()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMAV1:
            return codec_id_wmav1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMAV2:
            return codec_id_wmav2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MACE3:
            return codec_id_mace3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MACE6:
            return codec_id_mace6()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VMDAUDIO:
            return codec_id_vmdaudio()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SONIC:
            return codec_id_sonic()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SONIC_LS:
            return codec_id_sonic_ls()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FLAC:
            return codec_id_flac()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MP3ADU:
            return codec_id_mp3adu()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MP3ON4:
            return codec_id_mp3on4()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SHORTEN:
            return codec_id_shorten()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ALAC:
            return codec_id_alac()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WESTWOOD_SND1:
            return codec_id_westwood_snd1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_GSM:
            return codec_id_gsm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_QDM2:
            return codec_id_qdm2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_COOK:
            return codec_id_cook()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TRUESPEECH:
            return codec_id_truespeech()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TTA:
            return codec_id_tta()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SMACKAUDIO:
            return codec_id_smackaudio()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_QCELP:
            return codec_id_qcelp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WAVPACK:
            return codec_id_wavpack()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DSICINAUDIO:
            return codec_id_dsicinaudio()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ASAO:
            return codec_id_asao()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_NELLYMOSER:
            return codec_id_nellymoser()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMAVOICE:
            return codec_id_wmavoice()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMAPRO:
            return codec_id_wmapro()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WMALOSSLESS:
            return codec_id_wmalossless()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_IMC:
            return codec_id_imc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MUSEPACK7:
            return codec_id_musepack7()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MLP:
            return codec_id_mlp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_GSM_MS:
            return codec_id_gsm_ms()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ATRAC3:
            return codec_id_atrac3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VOXWARE:
            return codec_id_voxware()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APE:
            return codec_id_ape()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MUSEPACK8:
            return codec_id_musepack8()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SPEEX:
            return codec_id_speex()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ATRAC3P:
            return codec_id_atrac3p()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_EAC3:
            return codec_id_eac3()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SIPR:
            return codec_id_sipr()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MP1:
            return codec_id_mp1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TWINVQ:
            return codec_id_twinvq()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TRUEHD:
            return codec_id_truehd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MP4ALS:
            return codec_id_mp4als()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ATRAC1:
            return codec_id_atrac1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BINKAUDIO_RDFT:
            return codec_id_binkaudio_rdft()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BINKAUDIO_DCT:
            return codec_id_binkaudio_dct()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_AAC_LATM:
            return codec_id_aac_latm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_QDMC:
            return codec_id_qdmc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CELT:
            return codec_id_celt()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_G7231:
            return codec_id_g7231()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_G729:
            return codec_id_g729()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BMV_AUDIO:
            return codec_id_bmv_audio()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_RALF:
            return codec_id_ralf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_IAC:
            return codec_id_iac()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ILBC:
            return codec_id_ilbc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FFWAVESYNTH:
            return codec_id_ffwavesynth()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID8SVX_RAW:
            return codec_id8svx_raw()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PAF_AUDIO:
            return codec_id_paf_audio()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_OPUS:
            return codec_id_opus()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ATRAC3AL:
            return codec_id_atrac3al()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ATRAC3PAL:
            return codec_id_atrac3pal()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DOLBY_E:
            return codec_id_dolby_e()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DSD_LSBF:
            return codec_id_dsd_lsbf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DSD_MSBF:
            return codec_id_dsd_msbf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DSD_LSBF_PLANAR:
            return codec_id_dsd_lsbf_planar()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DSD_MSBF_PLANAR:
            return codec_id_dsd_msbf_planar()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DSS_SP:
            return codec_id_dss_sp()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DST:
            return codec_id_dst()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_EVRC:
            return codec_id_evrc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_INTERPLAY_ACM:
            return codec_id_interplay_acm()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_METASOUND:
            return codec_id_metasound()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ON2AVC:
            return codec_id_on2avc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TAK:
            return codec_id_tak()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XMA1:
            return codec_id_xma1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XMA2:
            return codec_id_xma2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_COMFORT_NOISE:
            return codec_id_comfort_noise()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APTX:
            return codec_id_aptx()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_APTX_HD:
            return codec_id_aptx_hd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SBC:
            return codec_id_sbc()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ATRAC9:
            return codec_id_atrac9()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CODEC2:
            return codec_id_codec2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_OGGTHEORA_DEPRECATED:
            return codec_id_oggtheora_deprecated()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DVD_SUBTITLE:
            return codec_id_dvd_subtitle()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DVB_SUBTITLE:
            return codec_id_dvb_subtitle()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TEXT:
            return codec_id_text()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XSUB:
            return codec_id_xsub()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SSA:
            return codec_id_ssa()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MOV_TEXT:
            return codec_id_mov_text()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_HDMV_PGS_SUBTITLE:
            return codec_id_hdmv_pgs_subtitle()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_DVB_TELETEXT:
            return codec_id_dvb_teletext()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SRT:
            return codec_id_srt()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MICRODVD:
            return codec_id_microdvd()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_EIA608:
            return codec_id_eia608()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_JACOSUB:
            return codec_id_jacosub()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SAMI:
            return codec_id_sami()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_REALTEXT:
            return codec_id_realtext()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SUBVIEWER:
            return codec_id_subviewer()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SUBRIP:
            return codec_id_subrip()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WEBVTT:
            return codec_id_webvtt()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_ASS:
            return codec_id_ass()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MPL2:
            return codec_id_mpl2()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PJS:
            return codec_id_pjs()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_STL:
            return codec_id_stl()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_SUBVIEWER1:
            return codec_id_subviewer1()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_VPLAYER:
            return codec_id_vplayer()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TTML:
            return codec_id_ttml()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_TTF:
            return codec_id_ttf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_BINTEXT:
            return codec_id_bintext()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_XBIN:
            return codec_id_xbin()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_IDF:
            return codec_id_idf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_OTF:
            return codec_id_otf()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_PROBE:
            return codec_id_probe()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MPEG2TS:
            return codec_id_mpeg2ts()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_MPEG4SYSTEMS:
            return codec_id_mpeg4systems()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FFMETADATA:
            return codec_id_ffmetadata()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_FFMPEG_OUT_OF_SYNC:
            return codec_id_ffmpeg_out_of_sync()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_WRAPPED_AVFRAME:
            return codec_id_wrapped_avframe()
        if self is VideoVideoStreamInfoTimedTextStreamCodecId.CODEC_ID_CAMM:
            return codec_id_camm()
