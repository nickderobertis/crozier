

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .system_message_info import SystemMessageInfo


class CreateTransactionResponse(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the transaction.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The primary status of the transaction. For details, see [Primary transaction statuses.] (https://developers.fireblocks.com/reference/primary-transaction-statuses)
    """

    system_messages: typing_extensions.Annotated[
        typing.Optional[SystemMessageInfo],
        FieldMetadata(alias="systemMessages"),
        pydantic.Field(alias="systemMessages"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
