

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


class FeedV2(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    active: typing.Optional[bool] = None
    alias: typing.Optional[str] = None
    url: typing.Optional[str] = None
    order: typing.Optional[int] = None
    mac_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="macAddress"), pydantic.Field(alias="macAddress")
    ] = None
    rover_port: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="roverPort"), pydantic.Field(alias="roverPort")
    ] = None
    ignore_embedded_klv: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ignoreEmbeddedKLV"), pydantic.Field(alias="ignoreEmbeddedKLV")
    ] = None
    source: typing.Optional[str] = None
    network_timeout: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="networkTimeout"), pydantic.Field(alias="networkTimeout")
    ] = None
    buffer_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bufferTime"), pydantic.Field(alias="bufferTime")
    ] = None
    rtsp_reliable: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rtspReliable"), pydantic.Field(alias="rtspReliable")
    ] = None
    thumbnail: typing.Optional[str] = None
    classification: typing.Optional[str] = None
    latitude: typing.Optional[str] = None
    longitude: typing.Optional[str] = None
    fov: typing.Optional[str] = None
    heading: typing.Optional[str] = None
    range: typing.Optional[str] = None
    width: typing.Optional[int] = None
    height: typing.Optional[int] = None
    bitrate: typing.Optional[int] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<feed>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="feed",
            attributes=[
                XmlAttribute(name="uid", value=self.uuid_),
                XmlAttribute(name="active", value=self.active),
                XmlAttribute(name="alias", value=self.alias),
                XmlAttribute(name="url", value=self.url),
                XmlAttribute(name="order", value=self.order),
                XmlAttribute(name="preferredMacAddress", value=self.mac_address),
                XmlAttribute(name="roverPort", value=self.rover_port),
                XmlAttribute(name="ignoreEmbeddedKLV", value=self.ignore_embedded_klv),
                XmlAttribute(name="source", value=self.source),
                XmlAttribute(name="timeout", value=self.network_timeout),
                XmlAttribute(name="buffer", value=self.buffer_time),
                XmlAttribute(name="rtspReliable", value=self.rtsp_reliable),
                XmlAttribute(name="thumbnail", value=self.thumbnail),
                XmlAttribute(name="classification", value=self.classification),
                XmlAttribute(name="latitude", value=self.latitude),
                XmlAttribute(name="longitude", value=self.longitude),
                XmlAttribute(name="fov", value=self.fov),
                XmlAttribute(name="heading", value=self.heading),
                XmlAttribute(name="range", value=self.range),
                XmlAttribute(name="width", value=self.width),
                XmlAttribute(name="height", value=self.height),
                XmlAttribute(name="bitrate", value=self.bitrate),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> FeedV2:
        """
        Parses a `<feed>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "feed")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                uuid_=xml_attribute(node, "uid"),
                active=xml_attribute(node, "active"),
                alias=xml_attribute(node, "alias"),
                url=xml_attribute(node, "url"),
                order=xml_attribute(node, "order"),
                mac_address=xml_attribute(node, "preferredMacAddress"),
                rover_port=xml_attribute(node, "roverPort"),
                ignore_embedded_klv=xml_attribute(node, "ignoreEmbeddedKLV"),
                source=xml_attribute(node, "source"),
                network_timeout=xml_attribute(node, "timeout"),
                buffer_time=xml_attribute(node, "buffer"),
                rtsp_reliable=xml_attribute(node, "rtspReliable"),
                thumbnail=xml_attribute(node, "thumbnail"),
                classification=xml_attribute(node, "classification"),
                latitude=xml_attribute(node, "latitude"),
                longitude=xml_attribute(node, "longitude"),
                fov=xml_attribute(node, "fov"),
                heading=xml_attribute(node, "heading"),
                range=xml_attribute(node, "range"),
                width=xml_attribute(node, "width"),
                height=xml_attribute(node, "height"),
                bitrate=xml_attribute(node, "bitrate"),
            ),
            node,
            {
                "uid",
                "active",
                "alias",
                "url",
                "order",
                "preferredMacAddress",
                "roverPort",
                "ignoreEmbeddedKLV",
                "source",
                "timeout",
                "buffer",
                "rtspReliable",
                "thumbnail",
                "classification",
                "latitude",
                "longitude",
                "fov",
                "heading",
                "range",
                "width",
                "height",
                "bitrate",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> FeedV2:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> FeedV2:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> FeedV2:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> FeedV2:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> FeedV2:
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
