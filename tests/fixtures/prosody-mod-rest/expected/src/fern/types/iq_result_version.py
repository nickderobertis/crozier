

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.xml_utilities import (
    XmlAttribute,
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
    xml_attribute,
    xml_content,
    xml_content_item,
)
from .iq_result_version_type import IqResultVersionType
from .version import Version


class IqResultVersion(UniversalBaseModel):
    """
    Version query response
    """

    type: typing.Optional[IqResultVersionType] = None
    version: typing.Optional[Version] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<iq>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="iq",
            attributes=[
                XmlAttribute(name="type", value=self.type),
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content, self.version),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        type: typing.Optional[IqResultVersionType] = None,
        version: typing.Optional[Version] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        type : typing.Optional[IqResultVersionType]

        version : typing.Optional[Version]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(type(self), {}, dict(type=type, version=version), extra_attributes)
        )
        self._content.extend(order_xml_content([], self.version))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> IqResultVersion:
        """
        Parses a `<iq>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "iq")
        content = xml_content(node, {"query": Version})
        model = build_xml_model(
            cls,
            dict(
                type=xml_attribute(node, "type"),
                version=xml_content_item(content, (Version,)),
            ),
            node,
            {"type"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> IqResultVersion:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> IqResultVersion:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> IqResultVersion:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> IqResultVersion:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> IqResultVersion:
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
