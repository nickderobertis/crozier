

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
from .dos_limit_rule import DosLimitRule


class DosRateLimiter(UniversalBaseModel):
    dos_limit_rule: typing_extensions.Annotated[
        typing.Optional[typing.List[DosLimitRule]],
        FieldMetadata(alias="dosLimitRule"),
        pydantic.Field(alias="dosLimitRule"),
    ] = None
    enabled: typing.Optional[bool] = None
    interval_seconds: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="intervalSeconds"), pydantic.Field(alias="intervalSeconds")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<dosRateLimiter>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="dosRateLimiter",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enabled", value=self.enabled),
                XmlAttribute(name="intervalSeconds", value=self.interval_seconds),
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content, self.dos_limit_rule),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        dos_limit_rule: typing.Optional[typing.List[DosLimitRule]] = None,
        enabled: typing.Optional[bool] = None,
        interval_seconds: typing.Optional[int] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        dos_limit_rule : typing.Optional[typing.List[DosLimitRule]]

        enabled : typing.Optional[bool]

        interval_seconds : typing.Optional[int]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {"intervalSeconds": "interval_seconds"},
                dict(dos_limit_rule=dos_limit_rule, enabled=enabled, interval_seconds=interval_seconds),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.dos_limit_rule))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> DosRateLimiter:
        """
        Parses a `<dosRateLimiter>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "dosRateLimiter")
        content = xml_content(node, {"dosLimitRule": DosLimitRule})
        model = build_xml_model(
            cls,
            dict(
                dos_limit_rule=xml_content_items(content, (DosLimitRule,), optional=True),
                enabled=xml_attribute(node, "enabled"),
                interval_seconds=xml_attribute(node, "intervalSeconds"),
            ),
            node,
            {"enabled", "intervalSeconds"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> DosRateLimiter:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> DosRateLimiter:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> DosRateLimiter:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> DosRateLimiter:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> DosRateLimiter:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: DosLimitRule) -> DosRateLimiter:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "dos_limit_rule", child)
        return self

    def add_dos_limit_rule(
        self,
        *,
        client_threshold_count: typing.Optional[int] = None,
        message_limit_per_interval: typing.Optional[int] = None,
        **extra_attributes: str,
    ) -> DosLimitRule:
        """
        Appends a `<dosLimitRule>` child element and returns it.

        Parameters
        ----------
        client_threshold_count : typing.Optional[int]

        message_limit_per_interval : typing.Optional[int]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = DosLimitRule(
            client_threshold_count=client_threshold_count,
            message_limit_per_interval=message_limit_per_interval,
            **extra_attributes,
        )
        append_xml_child(self, "dos_limit_rule", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow
