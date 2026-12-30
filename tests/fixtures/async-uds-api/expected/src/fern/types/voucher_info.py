

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VoucherInfo(UniversalBaseModel):
    """
    Voucher information.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    UDS voucher code.
    """

    qr_code_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="qrCodeText"),
        pydantic.Field(alias="qrCodeText", description="UDS voucher info for qrcode."),
    ] = None
    """
    UDS voucher info for qrcode.
    """

    qr_code128: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="qrCode128"),
        pydantic.Field(alias="qrCode128", description="Link for generate qrcode image (size 128)."),
    ] = None
    """
    Link for generate qrcode image (size 128).
    """

    qr_code256: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="qrCode256"),
        pydantic.Field(alias="qrCode256", description="Link for generate qrcode image (size 256)"),
    ] = None
    """
    Link for generate qrcode image (size 256)
    """

    expires_in: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="expiresIn"),
        pydantic.Field(alias="expiresIn", description="Voucher code expires in (UTC time-zone)."),
    ] = None
    """
    Voucher code expires in (UTC time-zone).
    """

    points: typing.Optional[float] = pydantic.Field(default=None)
    """
    Minimum points for withdrawal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
