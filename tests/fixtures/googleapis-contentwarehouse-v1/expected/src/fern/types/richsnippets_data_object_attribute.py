

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .proto2bridge_message_set import Proto2BridgeMessageSet


class RichsnippetsDataObjectAttribute(UniversalBaseModel):
    """
    Other attributes of the object.
    """

    cdata: typing.Optional[str] = None
    idata: typing.Optional[str] = pydantic.Field(default=None)
    """
    idata holds integer data under the attribute name, and could be interpreted differently according to the attribute name. Example: stores the ImadeData.docid used to generate thumbnails. idata will not be automatically converted into xml (the default behavior), but the behavior can be overwritten if necessary.
    """

    name: typing.Optional[str] = None
    subobject: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    A data object can have other data objects nested inside it. This is needed to represent Microformats and RDFa which have nestings e.g., a review with a business with an address, or a review with a rating object. See the Webmaster Central 2009/05 blog on "Introducing Rich Snippets".
    """

    tokenize: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether we should tokenize the value and cdata when generating restricts from this attribute.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Either of cdata or value should be present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
