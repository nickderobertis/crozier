

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from ..core.xml_utilities import (
    XmlComment,
    XmlContent,
    XmlElement,
    XmlNode,
    build_xml_model,
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_content,
    xml_content_item,
)
from .delivery_rate_limiter import DeliveryRateLimiter
from .dos_rate_limiter import DosRateLimiter
from .read_rate_limiter import ReadRateLimiter


class Qos(UniversalBaseModel):
    delivery_rate_limiter: typing_extensions.Annotated[
        typing.Optional[DeliveryRateLimiter],
        FieldMetadata(alias="deliveryRateLimiter"),
        pydantic.Field(alias="deliveryRateLimiter"),
    ] = None
    read_rate_limiter: typing_extensions.Annotated[
        typing.Optional[ReadRateLimiter],
        FieldMetadata(alias="readRateLimiter"),
        pydantic.Field(alias="readRateLimiter"),
    ] = None
    dos_rate_limiter: typing_extensions.Annotated[
        typing.Optional[DosRateLimiter], FieldMetadata(alias="dosRateLimiter"), pydantic.Field(alias="dosRateLimiter")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<qos>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="qos",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(
                self._content, self.delivery_rate_limiter, self.read_rate_limiter, self.dos_rate_limiter
            ),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        delivery_rate_limiter: typing.Optional[DeliveryRateLimiter] = None,
        read_rate_limiter: typing.Optional[ReadRateLimiter] = None,
        dos_rate_limiter: typing.Optional[DosRateLimiter] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        delivery_rate_limiter : typing.Optional[DeliveryRateLimiter]

        read_rate_limiter : typing.Optional[ReadRateLimiter]

        dos_rate_limiter : typing.Optional[DosRateLimiter]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {},
                dict(
                    delivery_rate_limiter=delivery_rate_limiter,
                    read_rate_limiter=read_rate_limiter,
                    dos_rate_limiter=dos_rate_limiter,
                ),
                extra_attributes,
            )
        )
        self._content.extend(
            order_xml_content([], self.delivery_rate_limiter, self.read_rate_limiter, self.dos_rate_limiter)
        )

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Qos:
        """
        Parses a `<qos>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "qos")
        content = xml_content(
            node,
            {
                "deliveryRateLimiter": DeliveryRateLimiter,
                "readRateLimiter": ReadRateLimiter,
                "dosRateLimiter": DosRateLimiter,
            },
        )
        model = build_xml_model(
            cls,
            dict(
                delivery_rate_limiter=xml_content_item(content, (DeliveryRateLimiter,)),
                read_rate_limiter=xml_content_item(content, (ReadRateLimiter,)),
                dos_rate_limiter=xml_content_item(content, (DosRateLimiter,)),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Qos:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Qos:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Qos:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Qos:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Qos:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow
