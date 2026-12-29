

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .transaction_code import TransactionCode


class PreAuthorizedCodeGrant(UniversalBaseModel):
    pre_authorized_code: typing_extensions.Annotated[
        str, FieldMetadata(alias="pre-authorized_code"), pydantic.Field(alias="pre-authorized_code")
    ]
    tx_code: typing.Optional[TransactionCode] = None
    interval: typing.Optional[float] = None
    authorization_server: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
