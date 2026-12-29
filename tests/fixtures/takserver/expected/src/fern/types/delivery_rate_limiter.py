

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from ..core.xml_utilities import (
    XmlAttribute,
    XmlComment,
    XmlContent,
    XmlElement,
    XmlNode,
    append_xml_child,
    build_xml_model,
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_content,
    xml_content_items,
)
from .rate_limit_rule import RateLimitRule


class DeliveryRateLimiter(UniversalBaseModel):
    rate_limit_rule: typing_extensions.Annotated[
        typing.Optional[typing.List[RateLimitRule]],
        FieldMetadata(alias="rateLimitRule"),
        pydantic.Field(alias="rateLimitRule"),
    ] = None
    enabled: typing.Optional[bool] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<deliveryRateLimiter>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="deliveryRateLimiter",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enabled", value=self.enabled),
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content, self.rate_limit_rule),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        rate_limit_rule: typing.Optional[typing.List[RateLimitRule]] = None,
        enabled: typing.Optional[bool] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        rate_limit_rule : typing.Optional[typing.List[RateLimitRule]]

        enabled : typing.Optional[bool]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self), {}, dict(rate_limit_rule=rate_limit_rule, enabled=enabled), extra_attributes
            )
        )
        self._content.extend(order_xml_content([], self.rate_limit_rule))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> DeliveryRateLimiter:
        """
        Parses a `<deliveryRateLimiter>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "deliveryRateLimiter")
        content = xml_content(node, {"rateLimitRule": RateLimitRule})
        model = build_xml_model(
            cls,
            dict(
                rate_limit_rule=xml_content_items(content, (RateLimitRule,), optional=True),
                enabled=xml_attribute(node, "enabled"),
            ),
            node,
            {"enabled"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> DeliveryRateLimiter:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> DeliveryRateLimiter:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> DeliveryRateLimiter:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> DeliveryRateLimiter:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> DeliveryRateLimiter:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: RateLimitRule) -> DeliveryRateLimiter:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "rate_limit_rule", child)
        return self

    def add_rate_limit_rule(
        self,
        *,
        client_threshold_count: typing.Optional[int] = None,
        reporting_rate_limit_seconds: typing.Optional[int] = None,
        **extra_attributes: str,
    ) -> RateLimitRule:
        """
        Appends a `<rateLimitRule>` child element and returns it.

        Parameters
        ----------
        client_threshold_count : typing.Optional[int]

        reporting_rate_limit_seconds : typing.Optional[int]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = RateLimitRule(
            client_threshold_count=client_threshold_count,
            reporting_rate_limit_seconds=reporting_rate_limit_seconds,
            **extra_attributes,
        )
        append_xml_child(self, "rate_limit_rule", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow
