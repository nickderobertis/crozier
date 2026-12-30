

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoVideoStreamInfoContainerId(enum.StrEnum):
    """
    Container Id.
    """

    CONTAINER_ID_NONE = "CONTAINER_ID_NONE"
    CONTAINER_ID_FOURXM = "CONTAINER_ID_FOURXM"
    CONTAINER_ID_AIFF = "CONTAINER_ID_AIFF"
    CONTAINER_ID_AMR = "CONTAINER_ID_AMR"
    CONTAINER_ID_ASF = "CONTAINER_ID_ASF"
    CONTAINER_ID_AU = "CONTAINER_ID_AU"
    CONTAINER_ID_AUDIO = "CONTAINER_ID_AUDIO"
    CONTAINER_ID_AVI = "CONTAINER_ID_AVI"
    CONTAINER_ID_AVISYNTH = "CONTAINER_ID_AVISYNTH"
    CONTAINER_ID_AVS = "CONTAINER_ID_AVS"
    CONTAINER_ID_DAUD = "CONTAINER_ID_DAUD"
    CONTAINER_ID_DC1394 = "CONTAINER_ID_DC1394"
    CONTAINER_ID_DSICIN = "CONTAINER_ID_DSICIN"
    CONTAINER_ID_DV1394 = "CONTAINER_ID_DV1394"
    CONTAINER_ID_DV = "CONTAINER_ID_DV"
    CONTAINER_ID_EA = "CONTAINER_ID_EA"
    CONTAINER_ID_FFM = "CONTAINER_ID_FFM"
    CONTAINER_ID_FLIC = "CONTAINER_ID_FLIC"
    CONTAINER_ID_FLV = "CONTAINER_ID_FLV"
    CONTAINER_ID_GIF = "CONTAINER_ID_GIF"
    CONTAINER_ID_VIDEO_GRAB_DEVICE = "CONTAINER_ID_VIDEO_GRAB_DEVICE"
    CONTAINER_ID_GXF = "CONTAINER_ID_GXF"
    CONTAINER_ID_IDCIN = "CONTAINER_ID_IDCIN"
    CONTAINER_ID_ROQ = "CONTAINER_ID_ROQ"
    CONTAINER_ID_IMAGE2 = "CONTAINER_ID_IMAGE2"
    CONTAINER_ID_IMAGE2PIPE = "CONTAINER_ID_IMAGE2PIPE"
    CONTAINER_ID_IMAGE = "CONTAINER_ID_IMAGE"
    CONTAINER_ID_IMAGEPIPE = "CONTAINER_ID_IMAGEPIPE"
    CONTAINER_ID_IPMOVIE = "CONTAINER_ID_IPMOVIE"
    CONTAINER_ID_MATROSKA = "CONTAINER_ID_MATROSKA"
    CONTAINER_ID_MM = "CONTAINER_ID_MM"
    CONTAINER_ID_MMF = "CONTAINER_ID_MMF"
    CONTAINER_ID_MOV = "CONTAINER_ID_MOV"
    CONTAINER_ID_MP3 = "CONTAINER_ID_MP3"
    CONTAINER_ID_MPEGPS = "CONTAINER_ID_MPEGPS"
    CONTAINER_ID_MPEGTS = "CONTAINER_ID_MPEGTS"
    CONTAINER_ID_MTV = "CONTAINER_ID_MTV"
    CONTAINER_ID_MXF = "CONTAINER_ID_MXF"
    CONTAINER_ID_NSV = "CONTAINER_ID_NSV"
    CONTAINER_ID_NUT = "CONTAINER_ID_NUT"
    CONTAINER_ID_NUV = "CONTAINER_ID_NUV"
    CONTAINER_ID_OGG = "CONTAINER_ID_OGG"
    CONTAINER_ID_STR = "CONTAINER_ID_STR"
    CONTAINER_ID_SHORTEN = "CONTAINER_ID_SHORTEN"
    CONTAINER_ID_FLAC = "CONTAINER_ID_FLAC"
    CONTAINER_ID_AC3 = "CONTAINER_ID_AC3"
    CONTAINER_ID_DTS = "CONTAINER_ID_DTS"
    CONTAINER_ID_AAC = "CONTAINER_ID_AAC"
    CONTAINER_ID_H261 = "CONTAINER_ID_H261"
    CONTAINER_ID_H263 = "CONTAINER_ID_H263"
    CONTAINER_ID_M4V = "CONTAINER_ID_M4V"
    CONTAINER_ID_H264 = "CONTAINER_ID_H264"
    CONTAINER_ID_MPEGVIDEO = "CONTAINER_ID_MPEGVIDEO"
    CONTAINER_ID_MJPEG = "CONTAINER_ID_MJPEG"
    CONTAINER_ID_INGENIENT = "CONTAINER_ID_INGENIENT"
    CONTAINER_ID_PCM_S16LE = "CONTAINER_ID_PCM_S16LE"
    CONTAINER_ID_PCM_S16BE = "CONTAINER_ID_PCM_S16BE"
    CONTAINER_ID_PCM_U16LE = "CONTAINER_ID_PCM_U16LE"
    CONTAINER_ID_PCM_U16BE = "CONTAINER_ID_PCM_U16BE"
    CONTAINER_ID_PCM_S8 = "CONTAINER_ID_PCM_S8"
    CONTAINER_ID_PCM_U8 = "CONTAINER_ID_PCM_U8"
    CONTAINER_ID_PCM_MULAW = "CONTAINER_ID_PCM_MULAW"
    CONTAINER_ID_PCM_ALAW = "CONTAINER_ID_PCM_ALAW"
    CONTAINER_ID_RAWVIDEO = "CONTAINER_ID_RAWVIDEO"
    CONTAINER_ID_RM = "CONTAINER_ID_RM"
    CONTAINER_ID_SDP = "CONTAINER_ID_SDP"
    CONTAINER_ID_REDIR = "CONTAINER_ID_REDIR"
    CONTAINER_ID_SEGAFILM = "CONTAINER_ID_SEGAFILM"
    CONTAINER_ID_VMD = "CONTAINER_ID_VMD"
    CONTAINER_ID_SMACKER = "CONTAINER_ID_SMACKER"
    CONTAINER_ID_SOL = "CONTAINER_ID_SOL"
    CONTAINER_ID_SWF = "CONTAINER_ID_SWF"
    CONTAINER_ID_TTA = "CONTAINER_ID_TTA"
    CONTAINER_ID_V4L2 = "CONTAINER_ID_V4L2"
    CONTAINER_ID_VOC = "CONTAINER_ID_VOC"
    CONTAINER_ID_WAV = "CONTAINER_ID_WAV"
    CONTAINER_ID_WC3 = "CONTAINER_ID_WC3"
    CONTAINER_ID_WSAUD = "CONTAINER_ID_WSAUD"
    CONTAINER_ID_WSVQA = "CONTAINER_ID_WSVQA"
    CONTAINER_ID_WV = "CONTAINER_ID_WV"
    CONTAINER_ID_YUV4MPEGPIPE = "CONTAINER_ID_YUV4MPEGPIPE"
    CONTAINER_ID_TIERTEXSEQ = "CONTAINER_ID_TIERTEXSEQ"
    CONTAINER_ID_WEBM = "CONTAINER_ID_WEBM"
    CONTAINER_ID_EAC3 = "CONTAINER_ID_EAC3"
    CONTAINER_ID_AA = "CONTAINER_ID_AA"
    CONTAINER_ID_ACM = "CONTAINER_ID_ACM"
    CONTAINER_ID_ACT = "CONTAINER_ID_ACT"
    CONTAINER_ID_ADF = "CONTAINER_ID_ADF"
    CONTAINER_ID_ADP = "CONTAINER_ID_ADP"
    CONTAINER_ID_ADS = "CONTAINER_ID_ADS"
    CONTAINER_ID_ADX = "CONTAINER_ID_ADX"
    CONTAINER_ID_AEA = "CONTAINER_ID_AEA"
    CONTAINER_ID_AFC = "CONTAINER_ID_AFC"
    CONTAINER_ID_AIX = "CONTAINER_ID_AIX"
    CONTAINER_ID_ANM = "CONTAINER_ID_ANM"
    CONTAINER_ID_APC = "CONTAINER_ID_APC"
    CONTAINER_ID_APE = "CONTAINER_ID_APE"
    CONTAINER_ID_APNG = "CONTAINER_ID_APNG"
    CONTAINER_ID_AQTITLE = "CONTAINER_ID_AQTITLE"
    CONTAINER_ID_ASF_O = "CONTAINER_ID_ASF_O"
    CONTAINER_ID_ASS = "CONTAINER_ID_ASS"
    CONTAINER_ID_AST = "CONTAINER_ID_AST"
    CONTAINER_ID_AVR = "CONTAINER_ID_AVR"
    CONTAINER_ID_BETHSOFTVID = "CONTAINER_ID_BETHSOFTVID"
    CONTAINER_ID_BFI = "CONTAINER_ID_BFI"
    CONTAINER_ID_BIN = "CONTAINER_ID_BIN"
    CONTAINER_ID_BINK = "CONTAINER_ID_BINK"
    CONTAINER_ID_BIT = "CONTAINER_ID_BIT"
    CONTAINER_ID_BMV = "CONTAINER_ID_BMV"
    CONTAINER_ID_BFSTM = "CONTAINER_ID_BFSTM"
    CONTAINER_ID_BRSTM = "CONTAINER_ID_BRSTM"
    CONTAINER_ID_BOA = "CONTAINER_ID_BOA"
    CONTAINER_ID_C93 = "CONTAINER_ID_C93"
    CONTAINER_ID_CAF = "CONTAINER_ID_CAF"
    CONTAINER_ID_CAVSVIDEO = "CONTAINER_ID_CAVSVIDEO"
    CONTAINER_ID_CDG = "CONTAINER_ID_CDG"
    CONTAINER_ID_CDXL = "CONTAINER_ID_CDXL"
    CONTAINER_ID_CINE = "CONTAINER_ID_CINE"
    CONTAINER_ID_CONCAT = "CONTAINER_ID_CONCAT"
    CONTAINER_ID_DATA = "CONTAINER_ID_DATA"
    CONTAINER_ID_DCSTR = "CONTAINER_ID_DCSTR"
    CONTAINER_ID_DFA = "CONTAINER_ID_DFA"
    CONTAINER_ID_DIRAC = "CONTAINER_ID_DIRAC"
    CONTAINER_ID_DNXHD = "CONTAINER_ID_DNXHD"
    CONTAINER_ID_DSF = "CONTAINER_ID_DSF"
    CONTAINER_ID_DSS = "CONTAINER_ID_DSS"
    CONTAINER_ID_DTSHD = "CONTAINER_ID_DTSHD"
    CONTAINER_ID_DVBSUB = "CONTAINER_ID_DVBSUB"
    CONTAINER_ID_DVBTXT = "CONTAINER_ID_DVBTXT"
    CONTAINER_ID_DXA = "CONTAINER_ID_DXA"
    CONTAINER_ID_EA_CDATA = "CONTAINER_ID_EA_CDATA"
    CONTAINER_ID_EPAF = "CONTAINER_ID_EPAF"
    CONTAINER_ID_FFMETADATA = "CONTAINER_ID_FFMETADATA"
    CONTAINER_ID_FILMSTRIP = "CONTAINER_ID_FILMSTRIP"
    CONTAINER_ID_FITS = "CONTAINER_ID_FITS"
    CONTAINER_ID_FRM = "CONTAINER_ID_FRM"
    CONTAINER_ID_FSB = "CONTAINER_ID_FSB"
    CONTAINER_ID_G722 = "CONTAINER_ID_G722"
    CONTAINER_ID_G7231 = "CONTAINER_ID_G723_1"
    CONTAINER_ID_G726 = "CONTAINER_ID_G726"
    CONTAINER_ID_G726LE = "CONTAINER_ID_G726LE"
    CONTAINER_ID_G729 = "CONTAINER_ID_G729"
    CONTAINER_ID_GDV = "CONTAINER_ID_GDV"
    CONTAINER_ID_GENH = "CONTAINER_ID_GENH"
    CONTAINER_ID_GSM = "CONTAINER_ID_GSM"
    CONTAINER_ID_HEVC = "CONTAINER_ID_HEVC"
    CONTAINER_ID_HNM = "CONTAINER_ID_HNM"
    CONTAINER_ID_ICO = "CONTAINER_ID_ICO"
    CONTAINER_ID_IDF = "CONTAINER_ID_IDF"
    CONTAINER_ID_IFF = "CONTAINER_ID_IFF"
    CONTAINER_ID_ILBC = "CONTAINER_ID_ILBC"
    CONTAINER_ID_ALIAS_PIX = "CONTAINER_ID_ALIAS_PIX"
    CONTAINER_ID_BRENDER_PIX = "CONTAINER_ID_BRENDER_PIX"
    CONTAINER_ID_IRCAM = "CONTAINER_ID_IRCAM"
    CONTAINER_ID_ISS = "CONTAINER_ID_ISS"
    CONTAINER_ID_IV8 = "CONTAINER_ID_IV8"
    CONTAINER_ID_IVF = "CONTAINER_ID_IVF"
    CONTAINER_ID_IVR = "CONTAINER_ID_IVR"
    CONTAINER_ID_JACOSUB = "CONTAINER_ID_JACOSUB"
    CONTAINER_ID_JV = "CONTAINER_ID_JV"
    CONTAINER_ID_LMLM4 = "CONTAINER_ID_LMLM4"
    CONTAINER_ID_LOAS = "CONTAINER_ID_LOAS"
    CONTAINER_ID_LRC = "CONTAINER_ID_LRC"
    CONTAINER_ID_LVF = "CONTAINER_ID_LVF"
    CONTAINER_ID_LXF = "CONTAINER_ID_LXF"
    CONTAINER_ID_MGSTS = "CONTAINER_ID_MGSTS"
    CONTAINER_ID_MICRODVD = "CONTAINER_ID_MICRODVD"
    CONTAINER_ID_MJPEG2000 = "CONTAINER_ID_MJPEG_2000"
    CONTAINER_ID_MLP = "CONTAINER_ID_MLP"
    CONTAINER_ID_MLV = "CONTAINER_ID_MLV"
    CONTAINER_ID_MPC = "CONTAINER_ID_MPC"
    CONTAINER_ID_MPC8 = "CONTAINER_ID_MPC8"
    CONTAINER_ID_MPEGTSRAW = "CONTAINER_ID_MPEGTSRAW"
    CONTAINER_ID_MPJPEG = "CONTAINER_ID_MPJPEG"
    CONTAINER_ID_MPL2 = "CONTAINER_ID_MPL2"
    CONTAINER_ID_MPSUB = "CONTAINER_ID_MPSUB"
    CONTAINER_ID_MSF = "CONTAINER_ID_MSF"
    CONTAINER_ID_MSNWCTCP = "CONTAINER_ID_MSNWCTCP"
    CONTAINER_ID_MTAF = "CONTAINER_ID_MTAF"
    CONTAINER_ID_MUSX = "CONTAINER_ID_MUSX"
    CONTAINER_ID_MV = "CONTAINER_ID_MV"
    CONTAINER_ID_MVI = "CONTAINER_ID_MVI"
    CONTAINER_ID_MXG = "CONTAINER_ID_MXG"
    CONTAINER_ID_NC = "CONTAINER_ID_NC"
    CONTAINER_ID_NISTSPHERE = "CONTAINER_ID_NISTSPHERE"
    CONTAINER_ID_OMA = "CONTAINER_ID_OMA"
    CONTAINER_ID_PAF = "CONTAINER_ID_PAF"
    CONTAINER_ID_ALAW = "CONTAINER_ID_ALAW"
    CONTAINER_ID_MULAW = "CONTAINER_ID_MULAW"
    CONTAINER_ID_F64BE = "CONTAINER_ID_F64BE"
    CONTAINER_ID_F64LE = "CONTAINER_ID_F64LE"
    CONTAINER_ID_F32BE = "CONTAINER_ID_F32BE"
    CONTAINER_ID_F32LE = "CONTAINER_ID_F32LE"
    CONTAINER_ID_S32BE = "CONTAINER_ID_S32BE"
    CONTAINER_ID_S32LE = "CONTAINER_ID_S32LE"
    CONTAINER_ID_S24BE = "CONTAINER_ID_S24BE"
    CONTAINER_ID_S24LE = "CONTAINER_ID_S24LE"
    CONTAINER_ID_S16BE = "CONTAINER_ID_S16BE"
    CONTAINER_ID_S16LE = "CONTAINER_ID_S16LE"
    CONTAINER_ID_S8 = "CONTAINER_ID_S8"
    CONTAINER_ID_U32BE = "CONTAINER_ID_U32BE"
    CONTAINER_ID_U32LE = "CONTAINER_ID_U32LE"
    CONTAINER_ID_U24BE = "CONTAINER_ID_U24BE"
    CONTAINER_ID_U24LE = "CONTAINER_ID_U24LE"
    CONTAINER_ID_U16BE = "CONTAINER_ID_U16BE"
    CONTAINER_ID_U16LE = "CONTAINER_ID_U16LE"
    CONTAINER_ID_U8 = "CONTAINER_ID_U8"
    CONTAINER_ID_PJS = "CONTAINER_ID_PJS"
    CONTAINER_ID_PMP = "CONTAINER_ID_PMP"
    CONTAINER_ID_PVA = "CONTAINER_ID_PVA"
    CONTAINER_ID_PVF = "CONTAINER_ID_PVF"
    CONTAINER_ID_QCP = "CONTAINER_ID_QCP"
    CONTAINER_ID_R3D = "CONTAINER_ID_R3D"
    CONTAINER_ID_REALTEXT = "CONTAINER_ID_REALTEXT"
    CONTAINER_ID_REDSPARK = "CONTAINER_ID_REDSPARK"
    CONTAINER_ID_RL2 = "CONTAINER_ID_RL2"
    CONTAINER_ID_RPL = "CONTAINER_ID_RPL"
    CONTAINER_ID_RSD = "CONTAINER_ID_RSD"
    CONTAINER_ID_RSO = "CONTAINER_ID_RSO"
    CONTAINER_ID_RTP = "CONTAINER_ID_RTP"
    CONTAINER_ID_RTSP = "CONTAINER_ID_RTSP"
    CONTAINER_ID_S337M = "CONTAINER_ID_S337M"
    CONTAINER_ID_SAMI = "CONTAINER_ID_SAMI"
    CONTAINER_ID_SAP = "CONTAINER_ID_SAP"
    CONTAINER_ID_SBG = "CONTAINER_ID_SBG"
    CONTAINER_ID_SCC = "CONTAINER_ID_SCC"
    CONTAINER_ID_SDR2 = "CONTAINER_ID_SDR2"
    CONTAINER_ID_SDS = "CONTAINER_ID_SDS"
    CONTAINER_ID_SDX = "CONTAINER_ID_SDX"
    CONTAINER_ID_FILM_CPK = "CONTAINER_ID_FILM_CPK"
    CONTAINER_ID_SHN = "CONTAINER_ID_SHN"
    CONTAINER_ID_SIFF = "CONTAINER_ID_SIFF"
    CONTAINER_ID_SLN = "CONTAINER_ID_SLN"
    CONTAINER_ID_SMJPEG = "CONTAINER_ID_SMJPEG"
    CONTAINER_ID_SMUSH = "CONTAINER_ID_SMUSH"
    CONTAINER_ID_SOX = "CONTAINER_ID_SOX"
    CONTAINER_ID_SPDIF = "CONTAINER_ID_SPDIF"
    CONTAINER_ID_SRT = "CONTAINER_ID_SRT"
    CONTAINER_ID_STL = "CONTAINER_ID_STL"
    CONTAINER_ID_SUBVIEWER1 = "CONTAINER_ID_SUBVIEWER1"
    CONTAINER_ID_SUBVIEWER = "CONTAINER_ID_SUBVIEWER"
    CONTAINER_ID_SUP = "CONTAINER_ID_SUP"
    CONTAINER_ID_SVAG = "CONTAINER_ID_SVAG"
    CONTAINER_ID_TAK = "CONTAINER_ID_TAK"
    CONTAINER_ID_TEDCAPTIONS = "CONTAINER_ID_TEDCAPTIONS"
    CONTAINER_ID_THP = "CONTAINER_ID_THP"
    CONTAINER_ID3DOSTR = "CONTAINER_ID_3DOSTR"
    CONTAINER_ID_TMV = "CONTAINER_ID_TMV"
    CONTAINER_ID_TRUEHD = "CONTAINER_ID_TRUEHD"
    CONTAINER_ID_TXD = "CONTAINER_ID_TXD"
    CONTAINER_ID_V210 = "CONTAINER_ID_V210"
    CONTAINER_ID_V210X = "CONTAINER_ID_V210X"
    CONTAINER_ID_VAG = "CONTAINER_ID_VAG"
    CONTAINER_ID_VC1 = "CONTAINER_ID_VC1"
    CONTAINER_ID_VC1TEST = "CONTAINER_ID_VC1TEST"
    CONTAINER_ID_VIVO = "CONTAINER_ID_VIVO"
    CONTAINER_ID_VOBSUB = "CONTAINER_ID_VOBSUB"
    CONTAINER_ID_VPK = "CONTAINER_ID_VPK"
    CONTAINER_ID_VPLAYER = "CONTAINER_ID_VPLAYER"
    CONTAINER_ID_VQF = "CONTAINER_ID_VQF"
    CONTAINER_ID_W64 = "CONTAINER_ID_W64"
    CONTAINER_ID_WC3MOVIE = "CONTAINER_ID_WC3MOVIE"
    CONTAINER_ID_WEBM_DASH_MANIFEST = "CONTAINER_ID_WEBM_DASH_MANIFEST"
    CONTAINER_ID_WEBVTT = "CONTAINER_ID_WEBVTT"
    CONTAINER_ID_WSD = "CONTAINER_ID_WSD"
    CONTAINER_ID_WTV = "CONTAINER_ID_WTV"
    CONTAINER_ID_WVE = "CONTAINER_ID_WVE"
    CONTAINER_ID_XA = "CONTAINER_ID_XA"
    CONTAINER_ID_XBIN = "CONTAINER_ID_XBIN"
    CONTAINER_ID_XMV = "CONTAINER_ID_XMV"
    CONTAINER_ID_XVAG = "CONTAINER_ID_XVAG"
    CONTAINER_ID_XWMA = "CONTAINER_ID_XWMA"
    CONTAINER_ID_YOP = "CONTAINER_ID_YOP"
    CONTAINER_ID_AMRNB = "CONTAINER_ID_AMRNB"
    CONTAINER_ID_AMRWB = "CONTAINER_ID_AMRWB"
    CONTAINER_ID_APTX = "CONTAINER_ID_APTX"
    CONTAINER_ID_NSP = "CONTAINER_ID_NSP"
    CONTAINER_ID_TY = "CONTAINER_ID_TY"
    CONTAINER_ID_APTX_HD = "CONTAINER_ID_APTX_HD"
    CONTAINER_ID_AVS2 = "CONTAINER_ID_AVS2"
    CONTAINER_ID_CODEC2 = "CONTAINER_ID_CODEC2"
    CONTAINER_ID_CODEC2RAW = "CONTAINER_ID_CODEC2RAW"
    CONTAINER_ID_SBC = "CONTAINER_ID_SBC"
    CONTAINER_ID_SER = "CONTAINER_ID_SER"
    CONTAINER_ID_AV1 = "CONTAINER_ID_AV1"
    CONTAINER_ID_OBU = "CONTAINER_ID_OBU"
    CONTAINER_ID_GOOGLE_INDEX = "CONTAINER_ID_GOOGLE_INDEX"
    CONTAINER_ID_MEDIASAMPLE = "CONTAINER_ID_MEDIASAMPLE"
    CONTAINER_ID_TOOTHLESS = "CONTAINER_ID_TOOTHLESS"
    CONTAINER_ID_MEDIASAMPLE_DEPRECATED = "CONTAINER_ID_MEDIASAMPLE_DEPRECATED"

    def visit(
        self,
        container_id_none: typing.Callable[[], T_Result],
        container_id_fourxm: typing.Callable[[], T_Result],
        container_id_aiff: typing.Callable[[], T_Result],
        container_id_amr: typing.Callable[[], T_Result],
        container_id_asf: typing.Callable[[], T_Result],
        container_id_au: typing.Callable[[], T_Result],
        container_id_audio: typing.Callable[[], T_Result],
        container_id_avi: typing.Callable[[], T_Result],
        container_id_avisynth: typing.Callable[[], T_Result],
        container_id_avs: typing.Callable[[], T_Result],
        container_id_daud: typing.Callable[[], T_Result],
        container_id_dc1394: typing.Callable[[], T_Result],
        container_id_dsicin: typing.Callable[[], T_Result],
        container_id_dv1394: typing.Callable[[], T_Result],
        container_id_dv: typing.Callable[[], T_Result],
        container_id_ea: typing.Callable[[], T_Result],
        container_id_ffm: typing.Callable[[], T_Result],
        container_id_flic: typing.Callable[[], T_Result],
        container_id_flv: typing.Callable[[], T_Result],
        container_id_gif: typing.Callable[[], T_Result],
        container_id_video_grab_device: typing.Callable[[], T_Result],
        container_id_gxf: typing.Callable[[], T_Result],
        container_id_idcin: typing.Callable[[], T_Result],
        container_id_roq: typing.Callable[[], T_Result],
        container_id_image2: typing.Callable[[], T_Result],
        container_id_image2pipe: typing.Callable[[], T_Result],
        container_id_image: typing.Callable[[], T_Result],
        container_id_imagepipe: typing.Callable[[], T_Result],
        container_id_ipmovie: typing.Callable[[], T_Result],
        container_id_matroska: typing.Callable[[], T_Result],
        container_id_mm: typing.Callable[[], T_Result],
        container_id_mmf: typing.Callable[[], T_Result],
        container_id_mov: typing.Callable[[], T_Result],
        container_id_mp3: typing.Callable[[], T_Result],
        container_id_mpegps: typing.Callable[[], T_Result],
        container_id_mpegts: typing.Callable[[], T_Result],
        container_id_mtv: typing.Callable[[], T_Result],
        container_id_mxf: typing.Callable[[], T_Result],
        container_id_nsv: typing.Callable[[], T_Result],
        container_id_nut: typing.Callable[[], T_Result],
        container_id_nuv: typing.Callable[[], T_Result],
        container_id_ogg: typing.Callable[[], T_Result],
        container_id_str: typing.Callable[[], T_Result],
        container_id_shorten: typing.Callable[[], T_Result],
        container_id_flac: typing.Callable[[], T_Result],
        container_id_ac3: typing.Callable[[], T_Result],
        container_id_dts: typing.Callable[[], T_Result],
        container_id_aac: typing.Callable[[], T_Result],
        container_id_h261: typing.Callable[[], T_Result],
        container_id_h263: typing.Callable[[], T_Result],
        container_id_m4v: typing.Callable[[], T_Result],
        container_id_h264: typing.Callable[[], T_Result],
        container_id_mpegvideo: typing.Callable[[], T_Result],
        container_id_mjpeg: typing.Callable[[], T_Result],
        container_id_ingenient: typing.Callable[[], T_Result],
        container_id_pcm_s16le: typing.Callable[[], T_Result],
        container_id_pcm_s16be: typing.Callable[[], T_Result],
        container_id_pcm_u16le: typing.Callable[[], T_Result],
        container_id_pcm_u16be: typing.Callable[[], T_Result],
        container_id_pcm_s8: typing.Callable[[], T_Result],
        container_id_pcm_u8: typing.Callable[[], T_Result],
        container_id_pcm_mulaw: typing.Callable[[], T_Result],
        container_id_pcm_alaw: typing.Callable[[], T_Result],
        container_id_rawvideo: typing.Callable[[], T_Result],
        container_id_rm: typing.Callable[[], T_Result],
        container_id_sdp: typing.Callable[[], T_Result],
        container_id_redir: typing.Callable[[], T_Result],
        container_id_segafilm: typing.Callable[[], T_Result],
        container_id_vmd: typing.Callable[[], T_Result],
        container_id_smacker: typing.Callable[[], T_Result],
        container_id_sol: typing.Callable[[], T_Result],
        container_id_swf: typing.Callable[[], T_Result],
        container_id_tta: typing.Callable[[], T_Result],
        container_id_v4l2: typing.Callable[[], T_Result],
        container_id_voc: typing.Callable[[], T_Result],
        container_id_wav: typing.Callable[[], T_Result],
        container_id_wc3: typing.Callable[[], T_Result],
        container_id_wsaud: typing.Callable[[], T_Result],
        container_id_wsvqa: typing.Callable[[], T_Result],
        container_id_wv: typing.Callable[[], T_Result],
        container_id_yuv4mpegpipe: typing.Callable[[], T_Result],
        container_id_tiertexseq: typing.Callable[[], T_Result],
        container_id_webm: typing.Callable[[], T_Result],
        container_id_eac3: typing.Callable[[], T_Result],
        container_id_aa: typing.Callable[[], T_Result],
        container_id_acm: typing.Callable[[], T_Result],
        container_id_act: typing.Callable[[], T_Result],
        container_id_adf: typing.Callable[[], T_Result],
        container_id_adp: typing.Callable[[], T_Result],
        container_id_ads: typing.Callable[[], T_Result],
        container_id_adx: typing.Callable[[], T_Result],
        container_id_aea: typing.Callable[[], T_Result],
        container_id_afc: typing.Callable[[], T_Result],
        container_id_aix: typing.Callable[[], T_Result],
        container_id_anm: typing.Callable[[], T_Result],
        container_id_apc: typing.Callable[[], T_Result],
        container_id_ape: typing.Callable[[], T_Result],
        container_id_apng: typing.Callable[[], T_Result],
        container_id_aqtitle: typing.Callable[[], T_Result],
        container_id_asf_o: typing.Callable[[], T_Result],
        container_id_ass: typing.Callable[[], T_Result],
        container_id_ast: typing.Callable[[], T_Result],
        container_id_avr: typing.Callable[[], T_Result],
        container_id_bethsoftvid: typing.Callable[[], T_Result],
        container_id_bfi: typing.Callable[[], T_Result],
        container_id_bin: typing.Callable[[], T_Result],
        container_id_bink: typing.Callable[[], T_Result],
        container_id_bit: typing.Callable[[], T_Result],
        container_id_bmv: typing.Callable[[], T_Result],
        container_id_bfstm: typing.Callable[[], T_Result],
        container_id_brstm: typing.Callable[[], T_Result],
        container_id_boa: typing.Callable[[], T_Result],
        container_id_c93: typing.Callable[[], T_Result],
        container_id_caf: typing.Callable[[], T_Result],
        container_id_cavsvideo: typing.Callable[[], T_Result],
        container_id_cdg: typing.Callable[[], T_Result],
        container_id_cdxl: typing.Callable[[], T_Result],
        container_id_cine: typing.Callable[[], T_Result],
        container_id_concat: typing.Callable[[], T_Result],
        container_id_data: typing.Callable[[], T_Result],
        container_id_dcstr: typing.Callable[[], T_Result],
        container_id_dfa: typing.Callable[[], T_Result],
        container_id_dirac: typing.Callable[[], T_Result],
        container_id_dnxhd: typing.Callable[[], T_Result],
        container_id_dsf: typing.Callable[[], T_Result],
        container_id_dss: typing.Callable[[], T_Result],
        container_id_dtshd: typing.Callable[[], T_Result],
        container_id_dvbsub: typing.Callable[[], T_Result],
        container_id_dvbtxt: typing.Callable[[], T_Result],
        container_id_dxa: typing.Callable[[], T_Result],
        container_id_ea_cdata: typing.Callable[[], T_Result],
        container_id_epaf: typing.Callable[[], T_Result],
        container_id_ffmetadata: typing.Callable[[], T_Result],
        container_id_filmstrip: typing.Callable[[], T_Result],
        container_id_fits: typing.Callable[[], T_Result],
        container_id_frm: typing.Callable[[], T_Result],
        container_id_fsb: typing.Callable[[], T_Result],
        container_id_g722: typing.Callable[[], T_Result],
        container_id_g7231: typing.Callable[[], T_Result],
        container_id_g726: typing.Callable[[], T_Result],
        container_id_g726le: typing.Callable[[], T_Result],
        container_id_g729: typing.Callable[[], T_Result],
        container_id_gdv: typing.Callable[[], T_Result],
        container_id_genh: typing.Callable[[], T_Result],
        container_id_gsm: typing.Callable[[], T_Result],
        container_id_hevc: typing.Callable[[], T_Result],
        container_id_hnm: typing.Callable[[], T_Result],
        container_id_ico: typing.Callable[[], T_Result],
        container_id_idf: typing.Callable[[], T_Result],
        container_id_iff: typing.Callable[[], T_Result],
        container_id_ilbc: typing.Callable[[], T_Result],
        container_id_alias_pix: typing.Callable[[], T_Result],
        container_id_brender_pix: typing.Callable[[], T_Result],
        container_id_ircam: typing.Callable[[], T_Result],
        container_id_iss: typing.Callable[[], T_Result],
        container_id_iv8: typing.Callable[[], T_Result],
        container_id_ivf: typing.Callable[[], T_Result],
        container_id_ivr: typing.Callable[[], T_Result],
        container_id_jacosub: typing.Callable[[], T_Result],
        container_id_jv: typing.Callable[[], T_Result],
        container_id_lmlm4: typing.Callable[[], T_Result],
        container_id_loas: typing.Callable[[], T_Result],
        container_id_lrc: typing.Callable[[], T_Result],
        container_id_lvf: typing.Callable[[], T_Result],
        container_id_lxf: typing.Callable[[], T_Result],
        container_id_mgsts: typing.Callable[[], T_Result],
        container_id_microdvd: typing.Callable[[], T_Result],
        container_id_mjpeg2000: typing.Callable[[], T_Result],
        container_id_mlp: typing.Callable[[], T_Result],
        container_id_mlv: typing.Callable[[], T_Result],
        container_id_mpc: typing.Callable[[], T_Result],
        container_id_mpc8: typing.Callable[[], T_Result],
        container_id_mpegtsraw: typing.Callable[[], T_Result],
        container_id_mpjpeg: typing.Callable[[], T_Result],
        container_id_mpl2: typing.Callable[[], T_Result],
        container_id_mpsub: typing.Callable[[], T_Result],
        container_id_msf: typing.Callable[[], T_Result],
        container_id_msnwctcp: typing.Callable[[], T_Result],
        container_id_mtaf: typing.Callable[[], T_Result],
        container_id_musx: typing.Callable[[], T_Result],
        container_id_mv: typing.Callable[[], T_Result],
        container_id_mvi: typing.Callable[[], T_Result],
        container_id_mxg: typing.Callable[[], T_Result],
        container_id_nc: typing.Callable[[], T_Result],
        container_id_nistsphere: typing.Callable[[], T_Result],
        container_id_oma: typing.Callable[[], T_Result],
        container_id_paf: typing.Callable[[], T_Result],
        container_id_alaw: typing.Callable[[], T_Result],
        container_id_mulaw: typing.Callable[[], T_Result],
        container_id_f64be: typing.Callable[[], T_Result],
        container_id_f64le: typing.Callable[[], T_Result],
        container_id_f32be: typing.Callable[[], T_Result],
        container_id_f32le: typing.Callable[[], T_Result],
        container_id_s32be: typing.Callable[[], T_Result],
        container_id_s32le: typing.Callable[[], T_Result],
        container_id_s24be: typing.Callable[[], T_Result],
        container_id_s24le: typing.Callable[[], T_Result],
        container_id_s16be: typing.Callable[[], T_Result],
        container_id_s16le: typing.Callable[[], T_Result],
        container_id_s8: typing.Callable[[], T_Result],
        container_id_u32be: typing.Callable[[], T_Result],
        container_id_u32le: typing.Callable[[], T_Result],
        container_id_u24be: typing.Callable[[], T_Result],
        container_id_u24le: typing.Callable[[], T_Result],
        container_id_u16be: typing.Callable[[], T_Result],
        container_id_u16le: typing.Callable[[], T_Result],
        container_id_u8: typing.Callable[[], T_Result],
        container_id_pjs: typing.Callable[[], T_Result],
        container_id_pmp: typing.Callable[[], T_Result],
        container_id_pva: typing.Callable[[], T_Result],
        container_id_pvf: typing.Callable[[], T_Result],
        container_id_qcp: typing.Callable[[], T_Result],
        container_id_r3d: typing.Callable[[], T_Result],
        container_id_realtext: typing.Callable[[], T_Result],
        container_id_redspark: typing.Callable[[], T_Result],
        container_id_rl2: typing.Callable[[], T_Result],
        container_id_rpl: typing.Callable[[], T_Result],
        container_id_rsd: typing.Callable[[], T_Result],
        container_id_rso: typing.Callable[[], T_Result],
        container_id_rtp: typing.Callable[[], T_Result],
        container_id_rtsp: typing.Callable[[], T_Result],
        container_id_s337m: typing.Callable[[], T_Result],
        container_id_sami: typing.Callable[[], T_Result],
        container_id_sap: typing.Callable[[], T_Result],
        container_id_sbg: typing.Callable[[], T_Result],
        container_id_scc: typing.Callable[[], T_Result],
        container_id_sdr2: typing.Callable[[], T_Result],
        container_id_sds: typing.Callable[[], T_Result],
        container_id_sdx: typing.Callable[[], T_Result],
        container_id_film_cpk: typing.Callable[[], T_Result],
        container_id_shn: typing.Callable[[], T_Result],
        container_id_siff: typing.Callable[[], T_Result],
        container_id_sln: typing.Callable[[], T_Result],
        container_id_smjpeg: typing.Callable[[], T_Result],
        container_id_smush: typing.Callable[[], T_Result],
        container_id_sox: typing.Callable[[], T_Result],
        container_id_spdif: typing.Callable[[], T_Result],
        container_id_srt: typing.Callable[[], T_Result],
        container_id_stl: typing.Callable[[], T_Result],
        container_id_subviewer1: typing.Callable[[], T_Result],
        container_id_subviewer: typing.Callable[[], T_Result],
        container_id_sup: typing.Callable[[], T_Result],
        container_id_svag: typing.Callable[[], T_Result],
        container_id_tak: typing.Callable[[], T_Result],
        container_id_tedcaptions: typing.Callable[[], T_Result],
        container_id_thp: typing.Callable[[], T_Result],
        container_id3dostr: typing.Callable[[], T_Result],
        container_id_tmv: typing.Callable[[], T_Result],
        container_id_truehd: typing.Callable[[], T_Result],
        container_id_txd: typing.Callable[[], T_Result],
        container_id_v210: typing.Callable[[], T_Result],
        container_id_v210x: typing.Callable[[], T_Result],
        container_id_vag: typing.Callable[[], T_Result],
        container_id_vc1: typing.Callable[[], T_Result],
        container_id_vc1test: typing.Callable[[], T_Result],
        container_id_vivo: typing.Callable[[], T_Result],
        container_id_vobsub: typing.Callable[[], T_Result],
        container_id_vpk: typing.Callable[[], T_Result],
        container_id_vplayer: typing.Callable[[], T_Result],
        container_id_vqf: typing.Callable[[], T_Result],
        container_id_w64: typing.Callable[[], T_Result],
        container_id_wc3movie: typing.Callable[[], T_Result],
        container_id_webm_dash_manifest: typing.Callable[[], T_Result],
        container_id_webvtt: typing.Callable[[], T_Result],
        container_id_wsd: typing.Callable[[], T_Result],
        container_id_wtv: typing.Callable[[], T_Result],
        container_id_wve: typing.Callable[[], T_Result],
        container_id_xa: typing.Callable[[], T_Result],
        container_id_xbin: typing.Callable[[], T_Result],
        container_id_xmv: typing.Callable[[], T_Result],
        container_id_xvag: typing.Callable[[], T_Result],
        container_id_xwma: typing.Callable[[], T_Result],
        container_id_yop: typing.Callable[[], T_Result],
        container_id_amrnb: typing.Callable[[], T_Result],
        container_id_amrwb: typing.Callable[[], T_Result],
        container_id_aptx: typing.Callable[[], T_Result],
        container_id_nsp: typing.Callable[[], T_Result],
        container_id_ty: typing.Callable[[], T_Result],
        container_id_aptx_hd: typing.Callable[[], T_Result],
        container_id_avs2: typing.Callable[[], T_Result],
        container_id_codec2: typing.Callable[[], T_Result],
        container_id_codec2raw: typing.Callable[[], T_Result],
        container_id_sbc: typing.Callable[[], T_Result],
        container_id_ser: typing.Callable[[], T_Result],
        container_id_av1: typing.Callable[[], T_Result],
        container_id_obu: typing.Callable[[], T_Result],
        container_id_google_index: typing.Callable[[], T_Result],
        container_id_mediasample: typing.Callable[[], T_Result],
        container_id_toothless: typing.Callable[[], T_Result],
        container_id_mediasample_deprecated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_NONE:
            return container_id_none()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FOURXM:
            return container_id_fourxm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AIFF:
            return container_id_aiff()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AMR:
            return container_id_amr()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ASF:
            return container_id_asf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AU:
            return container_id_au()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AUDIO:
            return container_id_audio()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AVI:
            return container_id_avi()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AVISYNTH:
            return container_id_avisynth()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AVS:
            return container_id_avs()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DAUD:
            return container_id_daud()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DC1394:
            return container_id_dc1394()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DSICIN:
            return container_id_dsicin()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DV1394:
            return container_id_dv1394()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DV:
            return container_id_dv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_EA:
            return container_id_ea()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FFM:
            return container_id_ffm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FLIC:
            return container_id_flic()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FLV:
            return container_id_flv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_GIF:
            return container_id_gif()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VIDEO_GRAB_DEVICE:
            return container_id_video_grab_device()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_GXF:
            return container_id_gxf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IDCIN:
            return container_id_idcin()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ROQ:
            return container_id_roq()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IMAGE2:
            return container_id_image2()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IMAGE2PIPE:
            return container_id_image2pipe()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IMAGE:
            return container_id_image()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IMAGEPIPE:
            return container_id_imagepipe()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IPMOVIE:
            return container_id_ipmovie()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MATROSKA:
            return container_id_matroska()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MM:
            return container_id_mm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MMF:
            return container_id_mmf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MOV:
            return container_id_mov()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MP3:
            return container_id_mp3()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPEGPS:
            return container_id_mpegps()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPEGTS:
            return container_id_mpegts()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MTV:
            return container_id_mtv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MXF:
            return container_id_mxf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_NSV:
            return container_id_nsv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_NUT:
            return container_id_nut()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_NUV:
            return container_id_nuv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_OGG:
            return container_id_ogg()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_STR:
            return container_id_str()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SHORTEN:
            return container_id_shorten()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FLAC:
            return container_id_flac()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AC3:
            return container_id_ac3()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DTS:
            return container_id_dts()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AAC:
            return container_id_aac()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_H261:
            return container_id_h261()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_H263:
            return container_id_h263()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_M4V:
            return container_id_m4v()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_H264:
            return container_id_h264()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPEGVIDEO:
            return container_id_mpegvideo()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MJPEG:
            return container_id_mjpeg()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_INGENIENT:
            return container_id_ingenient()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PCM_S16LE:
            return container_id_pcm_s16le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PCM_S16BE:
            return container_id_pcm_s16be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PCM_U16LE:
            return container_id_pcm_u16le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PCM_U16BE:
            return container_id_pcm_u16be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PCM_S8:
            return container_id_pcm_s8()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PCM_U8:
            return container_id_pcm_u8()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PCM_MULAW:
            return container_id_pcm_mulaw()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PCM_ALAW:
            return container_id_pcm_alaw()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_RAWVIDEO:
            return container_id_rawvideo()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_RM:
            return container_id_rm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SDP:
            return container_id_sdp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_REDIR:
            return container_id_redir()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SEGAFILM:
            return container_id_segafilm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VMD:
            return container_id_vmd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SMACKER:
            return container_id_smacker()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SOL:
            return container_id_sol()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SWF:
            return container_id_swf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TTA:
            return container_id_tta()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_V4L2:
            return container_id_v4l2()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VOC:
            return container_id_voc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WAV:
            return container_id_wav()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WC3:
            return container_id_wc3()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WSAUD:
            return container_id_wsaud()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WSVQA:
            return container_id_wsvqa()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WV:
            return container_id_wv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_YUV4MPEGPIPE:
            return container_id_yuv4mpegpipe()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TIERTEXSEQ:
            return container_id_tiertexseq()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WEBM:
            return container_id_webm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_EAC3:
            return container_id_eac3()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AA:
            return container_id_aa()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ACM:
            return container_id_acm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ACT:
            return container_id_act()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ADF:
            return container_id_adf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ADP:
            return container_id_adp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ADS:
            return container_id_ads()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ADX:
            return container_id_adx()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AEA:
            return container_id_aea()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AFC:
            return container_id_afc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AIX:
            return container_id_aix()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ANM:
            return container_id_anm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_APC:
            return container_id_apc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_APE:
            return container_id_ape()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_APNG:
            return container_id_apng()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AQTITLE:
            return container_id_aqtitle()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ASF_O:
            return container_id_asf_o()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ASS:
            return container_id_ass()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AST:
            return container_id_ast()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AVR:
            return container_id_avr()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BETHSOFTVID:
            return container_id_bethsoftvid()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BFI:
            return container_id_bfi()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BIN:
            return container_id_bin()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BINK:
            return container_id_bink()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BIT:
            return container_id_bit()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BMV:
            return container_id_bmv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BFSTM:
            return container_id_bfstm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BRSTM:
            return container_id_brstm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BOA:
            return container_id_boa()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_C93:
            return container_id_c93()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_CAF:
            return container_id_caf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_CAVSVIDEO:
            return container_id_cavsvideo()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_CDG:
            return container_id_cdg()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_CDXL:
            return container_id_cdxl()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_CINE:
            return container_id_cine()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_CONCAT:
            return container_id_concat()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DATA:
            return container_id_data()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DCSTR:
            return container_id_dcstr()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DFA:
            return container_id_dfa()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DIRAC:
            return container_id_dirac()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DNXHD:
            return container_id_dnxhd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DSF:
            return container_id_dsf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DSS:
            return container_id_dss()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DTSHD:
            return container_id_dtshd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DVBSUB:
            return container_id_dvbsub()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DVBTXT:
            return container_id_dvbtxt()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_DXA:
            return container_id_dxa()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_EA_CDATA:
            return container_id_ea_cdata()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_EPAF:
            return container_id_epaf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FFMETADATA:
            return container_id_ffmetadata()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FILMSTRIP:
            return container_id_filmstrip()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FITS:
            return container_id_fits()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FRM:
            return container_id_frm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FSB:
            return container_id_fsb()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_G722:
            return container_id_g722()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_G7231:
            return container_id_g7231()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_G726:
            return container_id_g726()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_G726LE:
            return container_id_g726le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_G729:
            return container_id_g729()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_GDV:
            return container_id_gdv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_GENH:
            return container_id_genh()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_GSM:
            return container_id_gsm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_HEVC:
            return container_id_hevc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_HNM:
            return container_id_hnm()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ICO:
            return container_id_ico()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IDF:
            return container_id_idf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IFF:
            return container_id_iff()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ILBC:
            return container_id_ilbc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ALIAS_PIX:
            return container_id_alias_pix()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_BRENDER_PIX:
            return container_id_brender_pix()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IRCAM:
            return container_id_ircam()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ISS:
            return container_id_iss()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IV8:
            return container_id_iv8()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IVF:
            return container_id_ivf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_IVR:
            return container_id_ivr()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_JACOSUB:
            return container_id_jacosub()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_JV:
            return container_id_jv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_LMLM4:
            return container_id_lmlm4()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_LOAS:
            return container_id_loas()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_LRC:
            return container_id_lrc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_LVF:
            return container_id_lvf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_LXF:
            return container_id_lxf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MGSTS:
            return container_id_mgsts()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MICRODVD:
            return container_id_microdvd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MJPEG2000:
            return container_id_mjpeg2000()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MLP:
            return container_id_mlp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MLV:
            return container_id_mlv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPC:
            return container_id_mpc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPC8:
            return container_id_mpc8()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPEGTSRAW:
            return container_id_mpegtsraw()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPJPEG:
            return container_id_mpjpeg()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPL2:
            return container_id_mpl2()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MPSUB:
            return container_id_mpsub()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MSF:
            return container_id_msf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MSNWCTCP:
            return container_id_msnwctcp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MTAF:
            return container_id_mtaf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MUSX:
            return container_id_musx()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MV:
            return container_id_mv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MVI:
            return container_id_mvi()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MXG:
            return container_id_mxg()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_NC:
            return container_id_nc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_NISTSPHERE:
            return container_id_nistsphere()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_OMA:
            return container_id_oma()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PAF:
            return container_id_paf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_ALAW:
            return container_id_alaw()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MULAW:
            return container_id_mulaw()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_F64BE:
            return container_id_f64be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_F64LE:
            return container_id_f64le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_F32BE:
            return container_id_f32be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_F32LE:
            return container_id_f32le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_S32BE:
            return container_id_s32be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_S32LE:
            return container_id_s32le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_S24BE:
            return container_id_s24be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_S24LE:
            return container_id_s24le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_S16BE:
            return container_id_s16be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_S16LE:
            return container_id_s16le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_S8:
            return container_id_s8()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_U32BE:
            return container_id_u32be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_U32LE:
            return container_id_u32le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_U24BE:
            return container_id_u24be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_U24LE:
            return container_id_u24le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_U16BE:
            return container_id_u16be()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_U16LE:
            return container_id_u16le()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_U8:
            return container_id_u8()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PJS:
            return container_id_pjs()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PMP:
            return container_id_pmp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PVA:
            return container_id_pva()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_PVF:
            return container_id_pvf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_QCP:
            return container_id_qcp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_R3D:
            return container_id_r3d()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_REALTEXT:
            return container_id_realtext()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_REDSPARK:
            return container_id_redspark()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_RL2:
            return container_id_rl2()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_RPL:
            return container_id_rpl()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_RSD:
            return container_id_rsd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_RSO:
            return container_id_rso()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_RTP:
            return container_id_rtp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_RTSP:
            return container_id_rtsp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_S337M:
            return container_id_s337m()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SAMI:
            return container_id_sami()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SAP:
            return container_id_sap()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SBG:
            return container_id_sbg()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SCC:
            return container_id_scc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SDR2:
            return container_id_sdr2()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SDS:
            return container_id_sds()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SDX:
            return container_id_sdx()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_FILM_CPK:
            return container_id_film_cpk()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SHN:
            return container_id_shn()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SIFF:
            return container_id_siff()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SLN:
            return container_id_sln()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SMJPEG:
            return container_id_smjpeg()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SMUSH:
            return container_id_smush()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SOX:
            return container_id_sox()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SPDIF:
            return container_id_spdif()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SRT:
            return container_id_srt()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_STL:
            return container_id_stl()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SUBVIEWER1:
            return container_id_subviewer1()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SUBVIEWER:
            return container_id_subviewer()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SUP:
            return container_id_sup()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SVAG:
            return container_id_svag()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TAK:
            return container_id_tak()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TEDCAPTIONS:
            return container_id_tedcaptions()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_THP:
            return container_id_thp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID3DOSTR:
            return container_id3dostr()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TMV:
            return container_id_tmv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TRUEHD:
            return container_id_truehd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TXD:
            return container_id_txd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_V210:
            return container_id_v210()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_V210X:
            return container_id_v210x()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VAG:
            return container_id_vag()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VC1:
            return container_id_vc1()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VC1TEST:
            return container_id_vc1test()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VIVO:
            return container_id_vivo()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VOBSUB:
            return container_id_vobsub()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VPK:
            return container_id_vpk()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VPLAYER:
            return container_id_vplayer()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_VQF:
            return container_id_vqf()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_W64:
            return container_id_w64()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WC3MOVIE:
            return container_id_wc3movie()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WEBM_DASH_MANIFEST:
            return container_id_webm_dash_manifest()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WEBVTT:
            return container_id_webvtt()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WSD:
            return container_id_wsd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WTV:
            return container_id_wtv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_WVE:
            return container_id_wve()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_XA:
            return container_id_xa()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_XBIN:
            return container_id_xbin()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_XMV:
            return container_id_xmv()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_XVAG:
            return container_id_xvag()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_XWMA:
            return container_id_xwma()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_YOP:
            return container_id_yop()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AMRNB:
            return container_id_amrnb()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AMRWB:
            return container_id_amrwb()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_APTX:
            return container_id_aptx()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_NSP:
            return container_id_nsp()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TY:
            return container_id_ty()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_APTX_HD:
            return container_id_aptx_hd()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AVS2:
            return container_id_avs2()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_CODEC2:
            return container_id_codec2()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_CODEC2RAW:
            return container_id_codec2raw()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SBC:
            return container_id_sbc()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_SER:
            return container_id_ser()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_AV1:
            return container_id_av1()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_OBU:
            return container_id_obu()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_GOOGLE_INDEX:
            return container_id_google_index()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MEDIASAMPLE:
            return container_id_mediasample()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_TOOTHLESS:
            return container_id_toothless()
        if self is VideoVideoStreamInfoContainerId.CONTAINER_ID_MEDIASAMPLE_DEPRECATED:
            return container_id_mediasample_deprecated()
