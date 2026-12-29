

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediaV1UploadPurpose(enum.StrEnum):
    """
    UploadPurpose maps to a concrete bucket on the server side.
     The client never passes a bucket name directly (guards against writing to arbitrary buckets).
    """

    UPLOAD_PURPOSE_UNSPECIFIED = "UPLOAD_PURPOSE_UNSPECIFIED"
    UPLOAD_PURPOSE_DONATE_SHOP = "UPLOAD_PURPOSE_DONATE_SHOP"
    UPLOAD_PURPOSE_SETTLEMENT = "UPLOAD_PURPOSE_SETTLEMENT"
    UPLOAD_PURPOSE_NEWS = "UPLOAD_PURPOSE_NEWS"

    def visit(
        self,
        upload_purpose_unspecified: typing.Callable[[], T_Result],
        upload_purpose_donate_shop: typing.Callable[[], T_Result],
        upload_purpose_settlement: typing.Callable[[], T_Result],
        upload_purpose_news: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MediaV1UploadPurpose.UPLOAD_PURPOSE_UNSPECIFIED:
            return upload_purpose_unspecified()
        if self is MediaV1UploadPurpose.UPLOAD_PURPOSE_DONATE_SHOP:
            return upload_purpose_donate_shop()
        if self is MediaV1UploadPurpose.UPLOAD_PURPOSE_SETTLEMENT:
            return upload_purpose_settlement()
        if self is MediaV1UploadPurpose.UPLOAD_PURPOSE_NEWS:
            return upload_purpose_news()
