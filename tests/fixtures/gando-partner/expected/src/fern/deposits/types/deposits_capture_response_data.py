

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class DepositsCaptureResponseData(UniversalBaseModel):
    captured_amount: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="capturedAmount"),
        pydantic.Field(alias="capturedAmount", description="Captured amount in EUR cents"),
    ]
    """
    Captured amount in EUR cents
    """

    status: str = pydantic.Field()
    """
    Capture outcome status from the payment processor
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
