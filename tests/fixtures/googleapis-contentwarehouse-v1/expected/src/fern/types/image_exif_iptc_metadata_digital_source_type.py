

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageExifIptcMetadataDigitalSourceType(enum.StrEnum):
    """
    See go/gi-annotations-indexing for more information.
    """

    DST_NOT_RECORDED = "DST_NOT_RECORDED"
    DST_TRAINED_ALGORITHMIC_MEDIA = "DST_TRAINED_ALGORITHMIC_MEDIA"
    DST_COMPOSITE_SYNTHETIC = "DST_COMPOSITE_SYNTHETIC"
    DST_ALGORITHMIC_MEDIA = "DST_ALGORITHMIC_MEDIA"

    def visit(
        self,
        dst_not_recorded: typing.Callable[[], T_Result],
        dst_trained_algorithmic_media: typing.Callable[[], T_Result],
        dst_composite_synthetic: typing.Callable[[], T_Result],
        dst_algorithmic_media: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageExifIptcMetadataDigitalSourceType.DST_NOT_RECORDED:
            return dst_not_recorded()
        if self is ImageExifIptcMetadataDigitalSourceType.DST_TRAINED_ALGORITHMIC_MEDIA:
            return dst_trained_algorithmic_media()
        if self is ImageExifIptcMetadataDigitalSourceType.DST_COMPOSITE_SYNTHETIC:
            return dst_composite_synthetic()
        if self is ImageExifIptcMetadataDigitalSourceType.DST_ALGORITHMIC_MEDIA:
            return dst_algorithmic_media()
