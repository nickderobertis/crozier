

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
    build_xml_model,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_content,
)


class Plugins(UniversalBaseModel):
    use_plugin_message_queue: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usePluginMessageQueue"),
        pydantic.Field(alias="usePluginMessageQueue"),
    ] = None
    allow_plugin_contacts: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowPluginContacts"), pydantic.Field(alias="allowPluginContacts")
    ] = None
    plugin_contact_cleanup_frequency_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pluginContactCleanupFrequencySeconds"),
        pydantic.Field(alias="pluginContactCleanupFrequencySeconds"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<plugins>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="plugins",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="usePluginMessageQueue", value=self.use_plugin_message_queue),
                XmlAttribute(name="allowPluginContacts", value=self.allow_plugin_contacts),
                XmlAttribute(
                    name="pluginContactCleanupFrequencySeconds", value=self.plugin_contact_cleanup_frequency_seconds
                ),
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Plugins:
        """
        Parses a `<plugins>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "plugins")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                use_plugin_message_queue=xml_attribute(node, "usePluginMessageQueue"),
                allow_plugin_contacts=xml_attribute(node, "allowPluginContacts"),
                plugin_contact_cleanup_frequency_seconds=xml_attribute(node, "pluginContactCleanupFrequencySeconds"),
            ),
            node,
            {"usePluginMessageQueue", "allowPluginContacts", "pluginContactCleanupFrequencySeconds"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Plugins:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Plugins:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Plugins:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Plugins:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Plugins:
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
