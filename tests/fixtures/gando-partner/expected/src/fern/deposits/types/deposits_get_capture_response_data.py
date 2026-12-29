

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class DepositsGetCaptureResponseData(UniversalBaseModel):
    amount_cents: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="amountCents"),
        pydantic.Field(alias="amountCents", description="Capture amount in EUR cents"),
    ]
    """
    Capture amount in EUR cents
    """

    fee_cents: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="feeCents"),
        pydantic.Field(alias="feeCents", description="Gando collection fee in EUR cents"),
    ]
    """
    Gando collection fee in EUR cents
    """

    net_cents: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="netCents"),
        pydantic.Field(alias="netCents", description="Net amount credited to the rental operator in EUR cents"),
    ]
    """
    Net amount credited to the rental operator in EUR cents
    """

    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Capture reason if provided
    """

    status: str = pydantic.Field()
    """
    Capture status (e.g. paid, pending, failed)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
