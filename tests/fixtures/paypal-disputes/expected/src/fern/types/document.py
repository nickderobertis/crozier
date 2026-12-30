

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Document(UniversalBaseModel):
    """
    An uploaded document as a binary object that supports a dispute.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The document name.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The downloadable URL for the document for which the client has access.<br/><br/><blockquote><strong>Note:</strong> Document download may require some configuration setup and available as a limited release at this time. For more information, reach out to your PayPal account manager.</blockquote>.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
