

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class DepositsSendDepositMailResponseData(UniversalBaseModel):
    link: str = pydantic.Field()
    """
    Deposit completion URL
    """

    success: bool = pydantic.Field()
    """
    Whether the email was accepted by the provider
    """

    message_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="messageId"),
        pydantic.Field(alias="messageId", description="Transactional email provider message id, when available"),
    ] = None
    """
    Transactional email provider message id, when available
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
