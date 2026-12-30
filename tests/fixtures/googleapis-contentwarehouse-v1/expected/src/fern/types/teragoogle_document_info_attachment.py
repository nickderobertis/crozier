

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .teragoogle_repository_attachment_options import TeragoogleRepositoryAttachmentOptions


class TeragoogleDocumentInfoAttachment(UniversalBaseModel):
    """
    Misc. attachments to be added to the dynamic repository the docservers build. These override any attachments created by parsing the GDocumentBase.
    """

    name: typing.Optional[str] = None
    options: typing.Optional[TeragoogleRepositoryAttachmentOptions] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
