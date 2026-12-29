

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoVideoStreamInfoVideoStreamPixFmt(enum.StrEnum):
    """
    Pixel format for the video stream.
    """

    PIX_FMT_NONE = "PIX_FMT_NONE"
    PIX_FMT_YUV420P = "PIX_FMT_YUV420P"
    PIX_FMT_YUYV422 = "PIX_FMT_YUYV422"
    PIX_FMT_RGB24 = "PIX_FMT_RGB24"
    PIX_FMT_BGR24 = "PIX_FMT_BGR24"
    PIX_FMT_YUV422P = "PIX_FMT_YUV422P"
    PIX_FMT_YUV444P = "PIX_FMT_YUV444P"
    PIX_FMT_RGB32 = "PIX_FMT_RGB32"
    PIX_FMT_YUV410P = "PIX_FMT_YUV410P"
    PIX_FMT_YUV411P = "PIX_FMT_YUV411P"
    PIX_FMT_RGB565 = "PIX_FMT_RGB565"
    PIX_FMT_RGB555 = "PIX_FMT_RGB555"
    PIX_FMT_GRAY8 = "PIX_FMT_GRAY8"
    PIX_FMT_MONOWHITE = "PIX_FMT_MONOWHITE"
    PIX_FMT_MONOBLACK = "PIX_FMT_MONOBLACK"
    PIX_FMT_PAL8 = "PIX_FMT_PAL8"
    PIX_FMT_YUVJ420P = "PIX_FMT_YUVJ420P"
    PIX_FMT_YUVJ422P = "PIX_FMT_YUVJ422P"
    PIX_FMT_YUVJ444P = "PIX_FMT_YUVJ444P"
    PIX_FMT_XVMC_MPEG2MC = "PIX_FMT_XVMC_MPEG2_MC"
    PIX_FMT_XVMC_MPEG2IDCT = "PIX_FMT_XVMC_MPEG2_IDCT"
    PIX_FMT_UYVY422 = "PIX_FMT_UYVY422"
    PIX_FMT_UYYVYY411 = "PIX_FMT_UYYVYY411"
    PIX_FMT_BGR32 = "PIX_FMT_BGR32"
    PIX_FMT_BGR565 = "PIX_FMT_BGR565"
    PIX_FMT_BGR555 = "PIX_FMT_BGR555"
    PIX_FMT_BGR8 = "PIX_FMT_BGR8"
    PIX_FMT_BGR4 = "PIX_FMT_BGR4"
    PIX_FMT_BGR4BYTE = "PIX_FMT_BGR4_BYTE"
    PIX_FMT_RGB8 = "PIX_FMT_RGB8"
    PIX_FMT_RGB4 = "PIX_FMT_RGB4"
    PIX_FMT_RGB4BYTE = "PIX_FMT_RGB4_BYTE"
    PIX_FMT_NV12 = "PIX_FMT_NV12"
    PIX_FMT_NV21 = "PIX_FMT_NV21"
    PIX_FMT_RGB321 = "PIX_FMT_RGB32_1"
    PIX_FMT_BGR321 = "PIX_FMT_BGR32_1"
    PIX_FMT_GRAY16BE = "PIX_FMT_GRAY16BE"
    PIX_FMT_GRAY16LE = "PIX_FMT_GRAY16LE"
    PIX_FMT_YUV440P = "PIX_FMT_YUV440P"
    PIX_FMT_YUVJ440P = "PIX_FMT_YUVJ440P"
    PIX_FMT_YUVA420P = "PIX_FMT_YUVA420P"
    PIX_FMT_VDPAU_H264 = "PIX_FMT_VDPAU_H264"
    PIX_FMT_VDPAU_MPEG1 = "PIX_FMT_VDPAU_MPEG1"
    PIX_FMT_VDPAU_MPEG2 = "PIX_FMT_VDPAU_MPEG2"
    PIX_FMT_VDPAU_WMV3 = "PIX_FMT_VDPAU_WMV3"
    PIX_FMT_VDPAU_VC1 = "PIX_FMT_VDPAU_VC1"
    PIX_FMT_RGB48BE = "PIX_FMT_RGB48BE"
    PIX_FMT_RGB48LE = "PIX_FMT_RGB48LE"
    PIX_FMT_RGB565BE = "PIX_FMT_RGB565BE"
    PIX_FMT_RGB555BE = "PIX_FMT_RGB555BE"
    PIX_FMT_BGR565BE = "PIX_FMT_BGR565BE"
    PIX_FMT_BGR555BE = "PIX_FMT_BGR555BE"
    PIX_FMT_VAAPI_MOCO = "PIX_FMT_VAAPI_MOCO"
    PIX_FMT_VAAPI_IDCT = "PIX_FMT_VAAPI_IDCT"
    PIX_FMT_VAAPI_VLD = "PIX_FMT_VAAPI_VLD"
    PIX_FMT_YUV420P16LE = "PIX_FMT_YUV420P16LE"
    PIX_FMT_YUV420P16BE = "PIX_FMT_YUV420P16BE"
    PIX_FMT_YUV422P16LE = "PIX_FMT_YUV422P16LE"
    PIX_FMT_YUV422P16BE = "PIX_FMT_YUV422P16BE"
    PIX_FMT_YUV444P16LE = "PIX_FMT_YUV444P16LE"
    PIX_FMT_YUV444P16BE = "PIX_FMT_YUV444P16BE"
    PIX_FMT_VDPAU_MPEG4 = "PIX_FMT_VDPAU_MPEG4"
    PIX_FMT_DXVA2VLD = "PIX_FMT_DXVA2_VLD"
    PIX_FMT_RGB444LE = "PIX_FMT_RGB444LE"
    PIX_FMT_RGB444BE = "PIX_FMT_RGB444BE"
    PIX_FMT_BGR444LE = "PIX_FMT_BGR444LE"
    PIX_FMT_BGR444BE = "PIX_FMT_BGR444BE"
    PIX_FMT_GRAY8A = "PIX_FMT_GRAY8A"
    PIX_FMT_BGR48BE = "PIX_FMT_BGR48BE"
    PIX_FMT_BGR48LE = "PIX_FMT_BGR48LE"
    PIX_FMT_YUV420P9BE = "PIX_FMT_YUV420P9BE"
    PIX_FMT_YUV420P9LE = "PIX_FMT_YUV420P9LE"
    PIX_FMT_YUV420P10BE = "PIX_FMT_YUV420P10BE"
    PIX_FMT_YUV420P10LE = "PIX_FMT_YUV420P10LE"
    PIX_FMT_YUV422P10BE = "PIX_FMT_YUV422P10BE"
    PIX_FMT_YUV422P10LE = "PIX_FMT_YUV422P10LE"
    PIX_FMT_YUV444P9BE = "PIX_FMT_YUV444P9BE"
    PIX_FMT_YUV444P9LE = "PIX_FMT_YUV444P9LE"
    PIX_FMT_YUV444P10BE = "PIX_FMT_YUV444P10BE"
    PIX_FMT_YUV444P10LE = "PIX_FMT_YUV444P10LE"
    PIX_FMT_YUV422P9BE = "PIX_FMT_YUV422P9BE"
    PIX_FMT_YUV422P9LE = "PIX_FMT_YUV422P9LE"
    PIX_FMT_VDA_VLD = "PIX_FMT_VDA_VLD"
    PIX_FMT_RGBA64BE = "PIX_FMT_RGBA64BE"
    PIX_FMT_RGBA64LE = "PIX_FMT_RGBA64LE"
    PIX_FMT_BGRA64BE = "PIX_FMT_BGRA64BE"
    PIX_FMT_BGRA64LE = "PIX_FMT_BGRA64LE"
    PIX_FMT_GBRP = "PIX_FMT_GBRP"
    PIX_FMT_GBRP9BE = "PIX_FMT_GBRP9BE"
    PIX_FMT_GBRP9LE = "PIX_FMT_GBRP9LE"
    PIX_FMT_GBRP10BE = "PIX_FMT_GBRP10BE"
    PIX_FMT_GBRP10LE = "PIX_FMT_GBRP10LE"
    PIX_FMT_GBRP16BE = "PIX_FMT_GBRP16BE"
    PIX_FMT_GBRP16LE = "PIX_FMT_GBRP16LE"
    PIX_FMT0RGB = "PIX_FMT_0RGB"
    PIX_FMT_RGB0 = "PIX_FMT_RGB0"
    PIX_FMT0BGR = "PIX_FMT_0BGR"
    PIX_FMT_BGR0 = "PIX_FMT_BGR0"
    PIX_FMT_YUVA444P = "PIX_FMT_YUVA444P"
    PIX_FMT_YUVA422P = "PIX_FMT_YUVA422P"
    PIX_FMT_YUV420P12BE = "PIX_FMT_YUV420P12BE"
    PIX_FMT_YUV420P12LE = "PIX_FMT_YUV420P12LE"
    PIX_FMT_YUV420P14BE = "PIX_FMT_YUV420P14BE"
    PIX_FMT_YUV420P14LE = "PIX_FMT_YUV420P14LE"
    PIX_FMT_YUV422P12BE = "PIX_FMT_YUV422P12BE"
    PIX_FMT_YUV422P12LE = "PIX_FMT_YUV422P12LE"
    PIX_FMT_YUV422P14BE = "PIX_FMT_YUV422P14BE"
    PIX_FMT_YUV422P14LE = "PIX_FMT_YUV422P14LE"
    PIX_FMT_YUV444P12BE = "PIX_FMT_YUV444P12BE"
    PIX_FMT_YUV444P12LE = "PIX_FMT_YUV444P12LE"
    PIX_FMT_YUV444P14BE = "PIX_FMT_YUV444P14BE"
    PIX_FMT_YUV444P14LE = "PIX_FMT_YUV444P14LE"
    PIX_FMT_GBRP12BE = "PIX_FMT_GBRP12BE"
    PIX_FMT_GBRP12LE = "PIX_FMT_GBRP12LE"
    PIX_FMT_GBRP14BE = "PIX_FMT_GBRP14BE"
    PIX_FMT_GBRP14LE = "PIX_FMT_GBRP14LE"
    PIX_FMT_ARGB = "PIX_FMT_ARGB"
    PIX_FMT_RGBA = "PIX_FMT_RGBA"
    PIX_FMT_ABGR = "PIX_FMT_ABGR"
    PIX_FMT_BGRA = "PIX_FMT_BGRA"
    PIX_FMT_RGB565LE = "PIX_FMT_RGB565LE"
    PIX_FMT_RGB555LE = "PIX_FMT_RGB555LE"
    PIX_FMT_BGR565LE = "PIX_FMT_BGR565LE"
    PIX_FMT_BGR555LE = "PIX_FMT_BGR555LE"
    PIX_FMT_VAAPI = "PIX_FMT_VAAPI"
    PIX_FMT_YA8 = "PIX_FMT_YA8"
    PIX_FMT_Y400A = "PIX_FMT_Y400A"
    PIX_FMT_YUVA420P9BE = "PIX_FMT_YUVA420P9BE"
    PIX_FMT_YUVA420P9LE = "PIX_FMT_YUVA420P9LE"
    PIX_FMT_YUVA422P9BE = "PIX_FMT_YUVA422P9BE"
    PIX_FMT_YUVA422P9LE = "PIX_FMT_YUVA422P9LE"
    PIX_FMT_YUVA444P9BE = "PIX_FMT_YUVA444P9BE"
    PIX_FMT_YUVA444P9LE = "PIX_FMT_YUVA444P9LE"
    PIX_FMT_YUVA420P10BE = "PIX_FMT_YUVA420P10BE"
    PIX_FMT_YUVA420P10LE = "PIX_FMT_YUVA420P10LE"
    PIX_FMT_YUVA422P10BE = "PIX_FMT_YUVA422P10BE"
    PIX_FMT_YUVA422P10LE = "PIX_FMT_YUVA422P10LE"
    PIX_FMT_YUVA444P10BE = "PIX_FMT_YUVA444P10BE"
    PIX_FMT_YUVA444P10LE = "PIX_FMT_YUVA444P10LE"
    PIX_FMT_YUVA420P16BE = "PIX_FMT_YUVA420P16BE"
    PIX_FMT_YUVA420P16LE = "PIX_FMT_YUVA420P16LE"
    PIX_FMT_YUVA422P16BE = "PIX_FMT_YUVA422P16BE"
    PIX_FMT_YUVA422P16LE = "PIX_FMT_YUVA422P16LE"
    PIX_FMT_YUVA444P16BE = "PIX_FMT_YUVA444P16BE"
    PIX_FMT_YUVA444P16LE = "PIX_FMT_YUVA444P16LE"
    PIX_FMT_VDPAU = "PIX_FMT_VDPAU"
    PIX_FMT_XYZ12LE = "PIX_FMT_XYZ12LE"
    PIX_FMT_XYZ12BE = "PIX_FMT_XYZ12BE"
    PIX_FMT_NV16 = "PIX_FMT_NV16"
    PIX_FMT_NV20LE = "PIX_FMT_NV20LE"
    PIX_FMT_NV20BE = "PIX_FMT_NV20BE"
    PIX_FMT_YVYU422 = "PIX_FMT_YVYU422"
    PIX_FMT_VDA = "PIX_FMT_VDA"
    PIX_FMT_YA16BE = "PIX_FMT_YA16BE"
    PIX_FMT_YA16LE = "PIX_FMT_YA16LE"
    PIX_FMT_GBRAP = "PIX_FMT_GBRAP"
    PIX_FMT_GBRAP16BE = "PIX_FMT_GBRAP16BE"
    PIX_FMT_GBRAP16LE = "PIX_FMT_GBRAP16LE"
    PIX_FMT_QSV = "PIX_FMT_QSV"
    PIX_FMT_MMAL = "PIX_FMT_MMAL"
    PIX_FMT_D3D11VA_VLD = "PIX_FMT_D3D11VA_VLD"
    PIX_FMT_CUDA = "PIX_FMT_CUDA"
    PIX_FMT_YUVJ411P = "PIX_FMT_YUVJ411P"
    PIX_FMT_BAYER_BGGR8 = "PIX_FMT_BAYER_BGGR8"
    PIX_FMT_BAYER_RGGB8 = "PIX_FMT_BAYER_RGGB8"
    PIX_FMT_BAYER_GBRG8 = "PIX_FMT_BAYER_GBRG8"
    PIX_FMT_BAYER_GRBG8 = "PIX_FMT_BAYER_GRBG8"
    PIX_FMT_BAYER_BGGR16LE = "PIX_FMT_BAYER_BGGR16LE"
    PIX_FMT_BAYER_BGGR16BE = "PIX_FMT_BAYER_BGGR16BE"
    PIX_FMT_BAYER_RGGB16LE = "PIX_FMT_BAYER_RGGB16LE"
    PIX_FMT_BAYER_RGGB16BE = "PIX_FMT_BAYER_RGGB16BE"
    PIX_FMT_BAYER_GBRG16LE = "PIX_FMT_BAYER_GBRG16LE"
    PIX_FMT_BAYER_GBRG16BE = "PIX_FMT_BAYER_GBRG16BE"
    PIX_FMT_BAYER_GRBG16LE = "PIX_FMT_BAYER_GRBG16LE"
    PIX_FMT_BAYER_GRBG16BE = "PIX_FMT_BAYER_GRBG16BE"
    PIX_FMT_XVMC = "PIX_FMT_XVMC"
    PIX_FMT_YUV440P10LE = "PIX_FMT_YUV440P10LE"
    PIX_FMT_YUV440P10BE = "PIX_FMT_YUV440P10BE"
    PIX_FMT_YUV440P12LE = "PIX_FMT_YUV440P12LE"
    PIX_FMT_YUV440P12BE = "PIX_FMT_YUV440P12BE"
    PIX_FMT_AYUV64LE = "PIX_FMT_AYUV64LE"
    PIX_FMT_AYUV64BE = "PIX_FMT_AYUV64BE"
    PIX_FMT_VIDEOTOOLBOX = "PIX_FMT_VIDEOTOOLBOX"
    PIX_FMT_P010LE = "PIX_FMT_P010LE"
    PIX_FMT_P010BE = "PIX_FMT_P010BE"
    PIX_FMT_GBRAP12BE = "PIX_FMT_GBRAP12BE"
    PIX_FMT_GBRAP12LE = "PIX_FMT_GBRAP12LE"
    PIX_FMT_GBRAP10BE = "PIX_FMT_GBRAP10BE"
    PIX_FMT_GBRAP10LE = "PIX_FMT_GBRAP10LE"
    PIX_FMT_MEDIACODEC = "PIX_FMT_MEDIACODEC"
    PIX_FMT_GRAY12BE = "PIX_FMT_GRAY12BE"
    PIX_FMT_GRAY12LE = "PIX_FMT_GRAY12LE"
    PIX_FMT_GRAY10BE = "PIX_FMT_GRAY10BE"
    PIX_FMT_GRAY10LE = "PIX_FMT_GRAY10LE"
    PIX_FMT_P016LE = "PIX_FMT_P016LE"
    PIX_FMT_P016BE = "PIX_FMT_P016BE"
    PIX_FMT_D3D11 = "PIX_FMT_D3D11"
    PIX_FMT_GRAY9BE = "PIX_FMT_GRAY9BE"
    PIX_FMT_GRAY9LE = "PIX_FMT_GRAY9LE"
    PIX_FMT_GBRPF32BE = "PIX_FMT_GBRPF32BE"
    PIX_FMT_GBRPF32LE = "PIX_FMT_GBRPF32LE"
    PIX_FMT_GBRAPF32BE = "PIX_FMT_GBRAPF32BE"
    PIX_FMT_GBRAPF32LE = "PIX_FMT_GBRAPF32LE"
    PIX_FMT_DRM_PRIME = "PIX_FMT_DRM_PRIME"
    PIX_FMT_GACCEL = "PIX_FMT_GACCEL"
    PIX_FMT_OPENCL = "PIX_FMT_OPENCL"
    PIX_FMT_GRAY14BE = "PIX_FMT_GRAY14BE"
    PIX_FMT_GRAY14LE = "PIX_FMT_GRAY14LE"
    PIX_FMT_GRAYF32BE = "PIX_FMT_GRAYF32BE"
    PIX_FMT_GRAYF32LE = "PIX_FMT_GRAYF32LE"
    PIX_FMT_VULKAN = "PIX_FMT_VULKAN"
    PIX_FMT_ID_FFMPEG_OUT_OF_SYNC = "PIX_FMT_ID_FFMPEG_OUT_OF_SYNC"

    def visit(
        self,
        pix_fmt_none: typing.Callable[[], T_Result],
        pix_fmt_yuv420p: typing.Callable[[], T_Result],
        pix_fmt_yuyv422: typing.Callable[[], T_Result],
        pix_fmt_rgb24: typing.Callable[[], T_Result],
        pix_fmt_bgr24: typing.Callable[[], T_Result],
        pix_fmt_yuv422p: typing.Callable[[], T_Result],
        pix_fmt_yuv444p: typing.Callable[[], T_Result],
        pix_fmt_rgb32: typing.Callable[[], T_Result],
        pix_fmt_yuv410p: typing.Callable[[], T_Result],
        pix_fmt_yuv411p: typing.Callable[[], T_Result],
        pix_fmt_rgb565: typing.Callable[[], T_Result],
        pix_fmt_rgb555: typing.Callable[[], T_Result],
        pix_fmt_gray8: typing.Callable[[], T_Result],
        pix_fmt_monowhite: typing.Callable[[], T_Result],
        pix_fmt_monoblack: typing.Callable[[], T_Result],
        pix_fmt_pal8: typing.Callable[[], T_Result],
        pix_fmt_yuvj420p: typing.Callable[[], T_Result],
        pix_fmt_yuvj422p: typing.Callable[[], T_Result],
        pix_fmt_yuvj444p: typing.Callable[[], T_Result],
        pix_fmt_xvmc_mpeg2mc: typing.Callable[[], T_Result],
        pix_fmt_xvmc_mpeg2idct: typing.Callable[[], T_Result],
        pix_fmt_uyvy422: typing.Callable[[], T_Result],
        pix_fmt_uyyvyy411: typing.Callable[[], T_Result],
        pix_fmt_bgr32: typing.Callable[[], T_Result],
        pix_fmt_bgr565: typing.Callable[[], T_Result],
        pix_fmt_bgr555: typing.Callable[[], T_Result],
        pix_fmt_bgr8: typing.Callable[[], T_Result],
        pix_fmt_bgr4: typing.Callable[[], T_Result],
        pix_fmt_bgr4byte: typing.Callable[[], T_Result],
        pix_fmt_rgb8: typing.Callable[[], T_Result],
        pix_fmt_rgb4: typing.Callable[[], T_Result],
        pix_fmt_rgb4byte: typing.Callable[[], T_Result],
        pix_fmt_nv12: typing.Callable[[], T_Result],
        pix_fmt_nv21: typing.Callable[[], T_Result],
        pix_fmt_rgb321: typing.Callable[[], T_Result],
        pix_fmt_bgr321: typing.Callable[[], T_Result],
        pix_fmt_gray16be: typing.Callable[[], T_Result],
        pix_fmt_gray16le: typing.Callable[[], T_Result],
        pix_fmt_yuv440p: typing.Callable[[], T_Result],
        pix_fmt_yuvj440p: typing.Callable[[], T_Result],
        pix_fmt_yuva420p: typing.Callable[[], T_Result],
        pix_fmt_vdpau_h264: typing.Callable[[], T_Result],
        pix_fmt_vdpau_mpeg1: typing.Callable[[], T_Result],
        pix_fmt_vdpau_mpeg2: typing.Callable[[], T_Result],
        pix_fmt_vdpau_wmv3: typing.Callable[[], T_Result],
        pix_fmt_vdpau_vc1: typing.Callable[[], T_Result],
        pix_fmt_rgb48be: typing.Callable[[], T_Result],
        pix_fmt_rgb48le: typing.Callable[[], T_Result],
        pix_fmt_rgb565be: typing.Callable[[], T_Result],
        pix_fmt_rgb555be: typing.Callable[[], T_Result],
        pix_fmt_bgr565be: typing.Callable[[], T_Result],
        pix_fmt_bgr555be: typing.Callable[[], T_Result],
        pix_fmt_vaapi_moco: typing.Callable[[], T_Result],
        pix_fmt_vaapi_idct: typing.Callable[[], T_Result],
        pix_fmt_vaapi_vld: typing.Callable[[], T_Result],
        pix_fmt_yuv420p16le: typing.Callable[[], T_Result],
        pix_fmt_yuv420p16be: typing.Callable[[], T_Result],
        pix_fmt_yuv422p16le: typing.Callable[[], T_Result],
        pix_fmt_yuv422p16be: typing.Callable[[], T_Result],
        pix_fmt_yuv444p16le: typing.Callable[[], T_Result],
        pix_fmt_yuv444p16be: typing.Callable[[], T_Result],
        pix_fmt_vdpau_mpeg4: typing.Callable[[], T_Result],
        pix_fmt_dxva2vld: typing.Callable[[], T_Result],
        pix_fmt_rgb444le: typing.Callable[[], T_Result],
        pix_fmt_rgb444be: typing.Callable[[], T_Result],
        pix_fmt_bgr444le: typing.Callable[[], T_Result],
        pix_fmt_bgr444be: typing.Callable[[], T_Result],
        pix_fmt_gray8a: typing.Callable[[], T_Result],
        pix_fmt_bgr48be: typing.Callable[[], T_Result],
        pix_fmt_bgr48le: typing.Callable[[], T_Result],
        pix_fmt_yuv420p9be: typing.Callable[[], T_Result],
        pix_fmt_yuv420p9le: typing.Callable[[], T_Result],
        pix_fmt_yuv420p10be: typing.Callable[[], T_Result],
        pix_fmt_yuv420p10le: typing.Callable[[], T_Result],
        pix_fmt_yuv422p10be: typing.Callable[[], T_Result],
        pix_fmt_yuv422p10le: typing.Callable[[], T_Result],
        pix_fmt_yuv444p9be: typing.Callable[[], T_Result],
        pix_fmt_yuv444p9le: typing.Callable[[], T_Result],
        pix_fmt_yuv444p10be: typing.Callable[[], T_Result],
        pix_fmt_yuv444p10le: typing.Callable[[], T_Result],
        pix_fmt_yuv422p9be: typing.Callable[[], T_Result],
        pix_fmt_yuv422p9le: typing.Callable[[], T_Result],
        pix_fmt_vda_vld: typing.Callable[[], T_Result],
        pix_fmt_rgba64be: typing.Callable[[], T_Result],
        pix_fmt_rgba64le: typing.Callable[[], T_Result],
        pix_fmt_bgra64be: typing.Callable[[], T_Result],
        pix_fmt_bgra64le: typing.Callable[[], T_Result],
        pix_fmt_gbrp: typing.Callable[[], T_Result],
        pix_fmt_gbrp9be: typing.Callable[[], T_Result],
        pix_fmt_gbrp9le: typing.Callable[[], T_Result],
        pix_fmt_gbrp10be: typing.Callable[[], T_Result],
        pix_fmt_gbrp10le: typing.Callable[[], T_Result],
        pix_fmt_gbrp16be: typing.Callable[[], T_Result],
        pix_fmt_gbrp16le: typing.Callable[[], T_Result],
        pix_fmt0rgb: typing.Callable[[], T_Result],
        pix_fmt_rgb0: typing.Callable[[], T_Result],
        pix_fmt0bgr: typing.Callable[[], T_Result],
        pix_fmt_bgr0: typing.Callable[[], T_Result],
        pix_fmt_yuva444p: typing.Callable[[], T_Result],
        pix_fmt_yuva422p: typing.Callable[[], T_Result],
        pix_fmt_yuv420p12be: typing.Callable[[], T_Result],
        pix_fmt_yuv420p12le: typing.Callable[[], T_Result],
        pix_fmt_yuv420p14be: typing.Callable[[], T_Result],
        pix_fmt_yuv420p14le: typing.Callable[[], T_Result],
        pix_fmt_yuv422p12be: typing.Callable[[], T_Result],
        pix_fmt_yuv422p12le: typing.Callable[[], T_Result],
        pix_fmt_yuv422p14be: typing.Callable[[], T_Result],
        pix_fmt_yuv422p14le: typing.Callable[[], T_Result],
        pix_fmt_yuv444p12be: typing.Callable[[], T_Result],
        pix_fmt_yuv444p12le: typing.Callable[[], T_Result],
        pix_fmt_yuv444p14be: typing.Callable[[], T_Result],
        pix_fmt_yuv444p14le: typing.Callable[[], T_Result],
        pix_fmt_gbrp12be: typing.Callable[[], T_Result],
        pix_fmt_gbrp12le: typing.Callable[[], T_Result],
        pix_fmt_gbrp14be: typing.Callable[[], T_Result],
        pix_fmt_gbrp14le: typing.Callable[[], T_Result],
        pix_fmt_argb: typing.Callable[[], T_Result],
        pix_fmt_rgba: typing.Callable[[], T_Result],
        pix_fmt_abgr: typing.Callable[[], T_Result],
        pix_fmt_bgra: typing.Callable[[], T_Result],
        pix_fmt_rgb565le: typing.Callable[[], T_Result],
        pix_fmt_rgb555le: typing.Callable[[], T_Result],
        pix_fmt_bgr565le: typing.Callable[[], T_Result],
        pix_fmt_bgr555le: typing.Callable[[], T_Result],
        pix_fmt_vaapi: typing.Callable[[], T_Result],
        pix_fmt_ya8: typing.Callable[[], T_Result],
        pix_fmt_y400a: typing.Callable[[], T_Result],
        pix_fmt_yuva420p9be: typing.Callable[[], T_Result],
        pix_fmt_yuva420p9le: typing.Callable[[], T_Result],
        pix_fmt_yuva422p9be: typing.Callable[[], T_Result],
        pix_fmt_yuva422p9le: typing.Callable[[], T_Result],
        pix_fmt_yuva444p9be: typing.Callable[[], T_Result],
        pix_fmt_yuva444p9le: typing.Callable[[], T_Result],
        pix_fmt_yuva420p10be: typing.Callable[[], T_Result],
        pix_fmt_yuva420p10le: typing.Callable[[], T_Result],
        pix_fmt_yuva422p10be: typing.Callable[[], T_Result],
        pix_fmt_yuva422p10le: typing.Callable[[], T_Result],
        pix_fmt_yuva444p10be: typing.Callable[[], T_Result],
        pix_fmt_yuva444p10le: typing.Callable[[], T_Result],
        pix_fmt_yuva420p16be: typing.Callable[[], T_Result],
        pix_fmt_yuva420p16le: typing.Callable[[], T_Result],
        pix_fmt_yuva422p16be: typing.Callable[[], T_Result],
        pix_fmt_yuva422p16le: typing.Callable[[], T_Result],
        pix_fmt_yuva444p16be: typing.Callable[[], T_Result],
        pix_fmt_yuva444p16le: typing.Callable[[], T_Result],
        pix_fmt_vdpau: typing.Callable[[], T_Result],
        pix_fmt_xyz12le: typing.Callable[[], T_Result],
        pix_fmt_xyz12be: typing.Callable[[], T_Result],
        pix_fmt_nv16: typing.Callable[[], T_Result],
        pix_fmt_nv20le: typing.Callable[[], T_Result],
        pix_fmt_nv20be: typing.Callable[[], T_Result],
        pix_fmt_yvyu422: typing.Callable[[], T_Result],
        pix_fmt_vda: typing.Callable[[], T_Result],
        pix_fmt_ya16be: typing.Callable[[], T_Result],
        pix_fmt_ya16le: typing.Callable[[], T_Result],
        pix_fmt_gbrap: typing.Callable[[], T_Result],
        pix_fmt_gbrap16be: typing.Callable[[], T_Result],
        pix_fmt_gbrap16le: typing.Callable[[], T_Result],
        pix_fmt_qsv: typing.Callable[[], T_Result],
        pix_fmt_mmal: typing.Callable[[], T_Result],
        pix_fmt_d3d11va_vld: typing.Callable[[], T_Result],
        pix_fmt_cuda: typing.Callable[[], T_Result],
        pix_fmt_yuvj411p: typing.Callable[[], T_Result],
        pix_fmt_bayer_bggr8: typing.Callable[[], T_Result],
        pix_fmt_bayer_rggb8: typing.Callable[[], T_Result],
        pix_fmt_bayer_gbrg8: typing.Callable[[], T_Result],
        pix_fmt_bayer_grbg8: typing.Callable[[], T_Result],
        pix_fmt_bayer_bggr16le: typing.Callable[[], T_Result],
        pix_fmt_bayer_bggr16be: typing.Callable[[], T_Result],
        pix_fmt_bayer_rggb16le: typing.Callable[[], T_Result],
        pix_fmt_bayer_rggb16be: typing.Callable[[], T_Result],
        pix_fmt_bayer_gbrg16le: typing.Callable[[], T_Result],
        pix_fmt_bayer_gbrg16be: typing.Callable[[], T_Result],
        pix_fmt_bayer_grbg16le: typing.Callable[[], T_Result],
        pix_fmt_bayer_grbg16be: typing.Callable[[], T_Result],
        pix_fmt_xvmc: typing.Callable[[], T_Result],
        pix_fmt_yuv440p10le: typing.Callable[[], T_Result],
        pix_fmt_yuv440p10be: typing.Callable[[], T_Result],
        pix_fmt_yuv440p12le: typing.Callable[[], T_Result],
        pix_fmt_yuv440p12be: typing.Callable[[], T_Result],
        pix_fmt_ayuv64le: typing.Callable[[], T_Result],
        pix_fmt_ayuv64be: typing.Callable[[], T_Result],
        pix_fmt_videotoolbox: typing.Callable[[], T_Result],
        pix_fmt_p010le: typing.Callable[[], T_Result],
        pix_fmt_p010be: typing.Callable[[], T_Result],
        pix_fmt_gbrap12be: typing.Callable[[], T_Result],
        pix_fmt_gbrap12le: typing.Callable[[], T_Result],
        pix_fmt_gbrap10be: typing.Callable[[], T_Result],
        pix_fmt_gbrap10le: typing.Callable[[], T_Result],
        pix_fmt_mediacodec: typing.Callable[[], T_Result],
        pix_fmt_gray12be: typing.Callable[[], T_Result],
        pix_fmt_gray12le: typing.Callable[[], T_Result],
        pix_fmt_gray10be: typing.Callable[[], T_Result],
        pix_fmt_gray10le: typing.Callable[[], T_Result],
        pix_fmt_p016le: typing.Callable[[], T_Result],
        pix_fmt_p016be: typing.Callable[[], T_Result],
        pix_fmt_d3d11: typing.Callable[[], T_Result],
        pix_fmt_gray9be: typing.Callable[[], T_Result],
        pix_fmt_gray9le: typing.Callable[[], T_Result],
        pix_fmt_gbrpf32be: typing.Callable[[], T_Result],
        pix_fmt_gbrpf32le: typing.Callable[[], T_Result],
        pix_fmt_gbrapf32be: typing.Callable[[], T_Result],
        pix_fmt_gbrapf32le: typing.Callable[[], T_Result],
        pix_fmt_drm_prime: typing.Callable[[], T_Result],
        pix_fmt_gaccel: typing.Callable[[], T_Result],
        pix_fmt_opencl: typing.Callable[[], T_Result],
        pix_fmt_gray14be: typing.Callable[[], T_Result],
        pix_fmt_gray14le: typing.Callable[[], T_Result],
        pix_fmt_grayf32be: typing.Callable[[], T_Result],
        pix_fmt_grayf32le: typing.Callable[[], T_Result],
        pix_fmt_vulkan: typing.Callable[[], T_Result],
        pix_fmt_id_ffmpeg_out_of_sync: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_NONE:
            return pix_fmt_none()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P:
            return pix_fmt_yuv420p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUYV422:
            return pix_fmt_yuyv422()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB24:
            return pix_fmt_rgb24()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR24:
            return pix_fmt_bgr24()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P:
            return pix_fmt_yuv422p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P:
            return pix_fmt_yuv444p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB32:
            return pix_fmt_rgb32()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV410P:
            return pix_fmt_yuv410p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV411P:
            return pix_fmt_yuv411p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB565:
            return pix_fmt_rgb565()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB555:
            return pix_fmt_rgb555()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY8:
            return pix_fmt_gray8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_MONOWHITE:
            return pix_fmt_monowhite()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_MONOBLACK:
            return pix_fmt_monoblack()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_PAL8:
            return pix_fmt_pal8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVJ420P:
            return pix_fmt_yuvj420p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVJ422P:
            return pix_fmt_yuvj422p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVJ444P:
            return pix_fmt_yuvj444p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_XVMC_MPEG2MC:
            return pix_fmt_xvmc_mpeg2mc()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_XVMC_MPEG2IDCT:
            return pix_fmt_xvmc_mpeg2idct()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_UYVY422:
            return pix_fmt_uyvy422()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_UYYVYY411:
            return pix_fmt_uyyvyy411()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR32:
            return pix_fmt_bgr32()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR565:
            return pix_fmt_bgr565()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR555:
            return pix_fmt_bgr555()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR8:
            return pix_fmt_bgr8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR4:
            return pix_fmt_bgr4()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR4BYTE:
            return pix_fmt_bgr4byte()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB8:
            return pix_fmt_rgb8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB4:
            return pix_fmt_rgb4()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB4BYTE:
            return pix_fmt_rgb4byte()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_NV12:
            return pix_fmt_nv12()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_NV21:
            return pix_fmt_nv21()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB321:
            return pix_fmt_rgb321()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR321:
            return pix_fmt_bgr321()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY16BE:
            return pix_fmt_gray16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY16LE:
            return pix_fmt_gray16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV440P:
            return pix_fmt_yuv440p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVJ440P:
            return pix_fmt_yuvj440p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA420P:
            return pix_fmt_yuva420p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDPAU_H264:
            return pix_fmt_vdpau_h264()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDPAU_MPEG1:
            return pix_fmt_vdpau_mpeg1()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDPAU_MPEG2:
            return pix_fmt_vdpau_mpeg2()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDPAU_WMV3:
            return pix_fmt_vdpau_wmv3()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDPAU_VC1:
            return pix_fmt_vdpau_vc1()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB48BE:
            return pix_fmt_rgb48be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB48LE:
            return pix_fmt_rgb48le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB565BE:
            return pix_fmt_rgb565be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB555BE:
            return pix_fmt_rgb555be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR565BE:
            return pix_fmt_bgr565be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR555BE:
            return pix_fmt_bgr555be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VAAPI_MOCO:
            return pix_fmt_vaapi_moco()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VAAPI_IDCT:
            return pix_fmt_vaapi_idct()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VAAPI_VLD:
            return pix_fmt_vaapi_vld()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P16LE:
            return pix_fmt_yuv420p16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P16BE:
            return pix_fmt_yuv420p16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P16LE:
            return pix_fmt_yuv422p16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P16BE:
            return pix_fmt_yuv422p16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P16LE:
            return pix_fmt_yuv444p16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P16BE:
            return pix_fmt_yuv444p16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDPAU_MPEG4:
            return pix_fmt_vdpau_mpeg4()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_DXVA2VLD:
            return pix_fmt_dxva2vld()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB444LE:
            return pix_fmt_rgb444le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB444BE:
            return pix_fmt_rgb444be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR444LE:
            return pix_fmt_bgr444le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR444BE:
            return pix_fmt_bgr444be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY8A:
            return pix_fmt_gray8a()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR48BE:
            return pix_fmt_bgr48be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR48LE:
            return pix_fmt_bgr48le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P9BE:
            return pix_fmt_yuv420p9be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P9LE:
            return pix_fmt_yuv420p9le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P10BE:
            return pix_fmt_yuv420p10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P10LE:
            return pix_fmt_yuv420p10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P10BE:
            return pix_fmt_yuv422p10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P10LE:
            return pix_fmt_yuv422p10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P9BE:
            return pix_fmt_yuv444p9be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P9LE:
            return pix_fmt_yuv444p9le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P10BE:
            return pix_fmt_yuv444p10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P10LE:
            return pix_fmt_yuv444p10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P9BE:
            return pix_fmt_yuv422p9be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P9LE:
            return pix_fmt_yuv422p9le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDA_VLD:
            return pix_fmt_vda_vld()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGBA64BE:
            return pix_fmt_rgba64be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGBA64LE:
            return pix_fmt_rgba64le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGRA64BE:
            return pix_fmt_bgra64be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGRA64LE:
            return pix_fmt_bgra64le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP:
            return pix_fmt_gbrp()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP9BE:
            return pix_fmt_gbrp9be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP9LE:
            return pix_fmt_gbrp9le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP10BE:
            return pix_fmt_gbrp10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP10LE:
            return pix_fmt_gbrp10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP16BE:
            return pix_fmt_gbrp16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP16LE:
            return pix_fmt_gbrp16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT0RGB:
            return pix_fmt0rgb()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB0:
            return pix_fmt_rgb0()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT0BGR:
            return pix_fmt0bgr()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR0:
            return pix_fmt_bgr0()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA444P:
            return pix_fmt_yuva444p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA422P:
            return pix_fmt_yuva422p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P12BE:
            return pix_fmt_yuv420p12be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P12LE:
            return pix_fmt_yuv420p12le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P14BE:
            return pix_fmt_yuv420p14be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV420P14LE:
            return pix_fmt_yuv420p14le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P12BE:
            return pix_fmt_yuv422p12be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P12LE:
            return pix_fmt_yuv422p12le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P14BE:
            return pix_fmt_yuv422p14be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV422P14LE:
            return pix_fmt_yuv422p14le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P12BE:
            return pix_fmt_yuv444p12be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P12LE:
            return pix_fmt_yuv444p12le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P14BE:
            return pix_fmt_yuv444p14be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV444P14LE:
            return pix_fmt_yuv444p14le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP12BE:
            return pix_fmt_gbrp12be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP12LE:
            return pix_fmt_gbrp12le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP14BE:
            return pix_fmt_gbrp14be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRP14LE:
            return pix_fmt_gbrp14le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_ARGB:
            return pix_fmt_argb()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGBA:
            return pix_fmt_rgba()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_ABGR:
            return pix_fmt_abgr()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGRA:
            return pix_fmt_bgra()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB565LE:
            return pix_fmt_rgb565le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_RGB555LE:
            return pix_fmt_rgb555le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR565LE:
            return pix_fmt_bgr565le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BGR555LE:
            return pix_fmt_bgr555le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VAAPI:
            return pix_fmt_vaapi()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YA8:
            return pix_fmt_ya8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_Y400A:
            return pix_fmt_y400a()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA420P9BE:
            return pix_fmt_yuva420p9be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA420P9LE:
            return pix_fmt_yuva420p9le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA422P9BE:
            return pix_fmt_yuva422p9be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA422P9LE:
            return pix_fmt_yuva422p9le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA444P9BE:
            return pix_fmt_yuva444p9be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA444P9LE:
            return pix_fmt_yuva444p9le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA420P10BE:
            return pix_fmt_yuva420p10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA420P10LE:
            return pix_fmt_yuva420p10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA422P10BE:
            return pix_fmt_yuva422p10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA422P10LE:
            return pix_fmt_yuva422p10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA444P10BE:
            return pix_fmt_yuva444p10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA444P10LE:
            return pix_fmt_yuva444p10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA420P16BE:
            return pix_fmt_yuva420p16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA420P16LE:
            return pix_fmt_yuva420p16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA422P16BE:
            return pix_fmt_yuva422p16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA422P16LE:
            return pix_fmt_yuva422p16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA444P16BE:
            return pix_fmt_yuva444p16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVA444P16LE:
            return pix_fmt_yuva444p16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDPAU:
            return pix_fmt_vdpau()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_XYZ12LE:
            return pix_fmt_xyz12le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_XYZ12BE:
            return pix_fmt_xyz12be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_NV16:
            return pix_fmt_nv16()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_NV20LE:
            return pix_fmt_nv20le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_NV20BE:
            return pix_fmt_nv20be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YVYU422:
            return pix_fmt_yvyu422()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VDA:
            return pix_fmt_vda()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YA16BE:
            return pix_fmt_ya16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YA16LE:
            return pix_fmt_ya16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAP:
            return pix_fmt_gbrap()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAP16BE:
            return pix_fmt_gbrap16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAP16LE:
            return pix_fmt_gbrap16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_QSV:
            return pix_fmt_qsv()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_MMAL:
            return pix_fmt_mmal()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_D3D11VA_VLD:
            return pix_fmt_d3d11va_vld()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_CUDA:
            return pix_fmt_cuda()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUVJ411P:
            return pix_fmt_yuvj411p()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_BGGR8:
            return pix_fmt_bayer_bggr8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_RGGB8:
            return pix_fmt_bayer_rggb8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_GBRG8:
            return pix_fmt_bayer_gbrg8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_GRBG8:
            return pix_fmt_bayer_grbg8()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_BGGR16LE:
            return pix_fmt_bayer_bggr16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_BGGR16BE:
            return pix_fmt_bayer_bggr16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_RGGB16LE:
            return pix_fmt_bayer_rggb16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_RGGB16BE:
            return pix_fmt_bayer_rggb16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_GBRG16LE:
            return pix_fmt_bayer_gbrg16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_GBRG16BE:
            return pix_fmt_bayer_gbrg16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_GRBG16LE:
            return pix_fmt_bayer_grbg16le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_BAYER_GRBG16BE:
            return pix_fmt_bayer_grbg16be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_XVMC:
            return pix_fmt_xvmc()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV440P10LE:
            return pix_fmt_yuv440p10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV440P10BE:
            return pix_fmt_yuv440p10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV440P12LE:
            return pix_fmt_yuv440p12le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_YUV440P12BE:
            return pix_fmt_yuv440p12be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_AYUV64LE:
            return pix_fmt_ayuv64le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_AYUV64BE:
            return pix_fmt_ayuv64be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VIDEOTOOLBOX:
            return pix_fmt_videotoolbox()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_P010LE:
            return pix_fmt_p010le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_P010BE:
            return pix_fmt_p010be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAP12BE:
            return pix_fmt_gbrap12be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAP12LE:
            return pix_fmt_gbrap12le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAP10BE:
            return pix_fmt_gbrap10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAP10LE:
            return pix_fmt_gbrap10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_MEDIACODEC:
            return pix_fmt_mediacodec()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY12BE:
            return pix_fmt_gray12be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY12LE:
            return pix_fmt_gray12le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY10BE:
            return pix_fmt_gray10be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY10LE:
            return pix_fmt_gray10le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_P016LE:
            return pix_fmt_p016le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_P016BE:
            return pix_fmt_p016be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_D3D11:
            return pix_fmt_d3d11()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY9BE:
            return pix_fmt_gray9be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY9LE:
            return pix_fmt_gray9le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRPF32BE:
            return pix_fmt_gbrpf32be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRPF32LE:
            return pix_fmt_gbrpf32le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAPF32BE:
            return pix_fmt_gbrapf32be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GBRAPF32LE:
            return pix_fmt_gbrapf32le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_DRM_PRIME:
            return pix_fmt_drm_prime()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GACCEL:
            return pix_fmt_gaccel()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_OPENCL:
            return pix_fmt_opencl()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY14BE:
            return pix_fmt_gray14be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAY14LE:
            return pix_fmt_gray14le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAYF32BE:
            return pix_fmt_grayf32be()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_GRAYF32LE:
            return pix_fmt_grayf32le()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_VULKAN:
            return pix_fmt_vulkan()
        if self is VideoVideoStreamInfoVideoStreamPixFmt.PIX_FMT_ID_FFMPEG_OUT_OF_SYNC:
            return pix_fmt_id_ffmpeg_out_of_sync()
