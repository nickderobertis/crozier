

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mail_v1coins_attachment_amount import MailV1CoinsAttachmentAmount


class MailV1CoinsAttachment(UniversalBaseModel):
    """
    CoinsAttachment grants donate-wallet coins.
    """

    amount: MailV1CoinsAttachmentAmount

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
