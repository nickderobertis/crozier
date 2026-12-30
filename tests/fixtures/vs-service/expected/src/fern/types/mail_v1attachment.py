

import typing

from .mail_v1attachment_coins import MailV1AttachmentCoins
from .mail_v1attachment_item import MailV1AttachmentItem

MailV1Attachment = typing.Union[MailV1AttachmentCoins, MailV1AttachmentItem]
