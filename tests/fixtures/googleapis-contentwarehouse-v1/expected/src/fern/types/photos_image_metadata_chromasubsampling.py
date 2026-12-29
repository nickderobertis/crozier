

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PhotosImageMetadataChromasubsampling(enum.StrEnum):
    """
    A typed representation that translates the values from ycbcrsubsampling.
    """

    UNKNOWN_CHROMA_SUBSAMPLING = "UNKNOWN_CHROMA_SUBSAMPLING"
    YCBCR410 = "YCBCR410"
    YCBCR411 = "YCBCR411"
    YCBCR420 = "YCBCR420"
    YCBCR422 = "YCBCR422"
    YCBCR444 = "YCBCR444"

    def visit(
        self,
        unknown_chroma_subsampling: typing.Callable[[], T_Result],
        ycbcr410: typing.Callable[[], T_Result],
        ycbcr411: typing.Callable[[], T_Result],
        ycbcr420: typing.Callable[[], T_Result],
        ycbcr422: typing.Callable[[], T_Result],
        ycbcr444: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PhotosImageMetadataChromasubsampling.UNKNOWN_CHROMA_SUBSAMPLING:
            return unknown_chroma_subsampling()
        if self is PhotosImageMetadataChromasubsampling.YCBCR410:
            return ycbcr410()
        if self is PhotosImageMetadataChromasubsampling.YCBCR411:
            return ycbcr411()
        if self is PhotosImageMetadataChromasubsampling.YCBCR420:
            return ycbcr420()
        if self is PhotosImageMetadataChromasubsampling.YCBCR422:
            return ycbcr422()
        if self is PhotosImageMetadataChromasubsampling.YCBCR444:
            return ycbcr444()
