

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
from .feed_v2 import FeedV2


class VideoConnection(UniversalBaseModel):
    active: typing.Optional[bool] = None
    alias: typing.Optional[str] = None
    thumbnail: typing.Optional[str] = None
    classification: typing.Optional[str] = None
    feeds: typing.Optional[typing.List[FeedV2]] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<videoCollection>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="videoCollection",
            attributes=[
                XmlAttribute(name="active", value=self.active),
                XmlAttribute(name="alias", value=self.alias),
                XmlAttribute(name="thumbnail", value=self.thumbnail),
                XmlAttribute(name="classification", value=self.classification),
                XmlAttribute(name="uid", value=self.uuid_),
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content, self.feeds),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        active: typing.Optional[bool] = None,
        alias: typing.Optional[str] = None,
        thumbnail: typing.Optional[str] = None,
        classification: typing.Optional[str] = None,
        feeds: typing.Optional[typing.List[FeedV2]] = None,
        uuid_: typing.Optional[str] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        active : typing.Optional[bool]

        alias : typing.Optional[str]

        thumbnail : typing.Optional[str]

        classification : typing.Optional[str]

        feeds : typing.Optional[typing.List[FeedV2]]

        uuid_ : typing.Optional[str]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {"uid": "uuid_"},
                dict(
                    active=active,
                    alias=alias,
                    thumbnail=thumbnail,
                    classification=classification,
                    feeds=feeds,
                    uuid_=uuid_,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.feeds))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> VideoConnection:
        """
        Parses a `<videoCollection>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "videoCollection")
        content = xml_content(node, {"feed": FeedV2})
        model = build_xml_model(
            cls,
            dict(
                active=xml_attribute(node, "active"),
                alias=xml_attribute(node, "alias"),
                thumbnail=xml_attribute(node, "thumbnail"),
                classification=xml_attribute(node, "classification"),
                feeds=xml_content_items(content, (FeedV2,), optional=True),
                uuid_=xml_attribute(node, "uid"),
            ),
            node,
            {"active", "alias", "thumbnail", "classification", "uid"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> VideoConnection:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> VideoConnection:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> VideoConnection:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> VideoConnection:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> VideoConnection:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: FeedV2) -> VideoConnection:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "feeds", child)
        return self

    def feed(
        self,
        *,
        uuid_: typing.Optional[str] = None,
        active: typing.Optional[bool] = None,
        alias: typing.Optional[str] = None,
        url: typing.Optional[str] = None,
        order: typing.Optional[int] = None,
        mac_address: typing.Optional[str] = None,
        rover_port: typing.Optional[str] = None,
        ignore_embedded_klv: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        network_timeout: typing.Optional[str] = None,
        buffer_time: typing.Optional[str] = None,
        rtsp_reliable: typing.Optional[str] = None,
        thumbnail: typing.Optional[str] = None,
        classification: typing.Optional[str] = None,
        latitude: typing.Optional[str] = None,
        longitude: typing.Optional[str] = None,
        fov: typing.Optional[str] = None,
        heading: typing.Optional[str] = None,
        range: typing.Optional[str] = None,
        width: typing.Optional[int] = None,
        height: typing.Optional[int] = None,
        bitrate: typing.Optional[int] = None,
        **extra_attributes: str,
    ) -> FeedV2:
        """
        Appends a `<feed>` child element and returns it.

        Parameters
        ----------
        uuid_ : typing.Optional[str]

        active : typing.Optional[bool]

        alias : typing.Optional[str]

        url : typing.Optional[str]

        order : typing.Optional[int]

        mac_address : typing.Optional[str]

        rover_port : typing.Optional[str]

        ignore_embedded_klv : typing.Optional[str]

        source : typing.Optional[str]

        network_timeout : typing.Optional[str]

        buffer_time : typing.Optional[str]

        rtsp_reliable : typing.Optional[str]

        thumbnail : typing.Optional[str]

        classification : typing.Optional[str]

        latitude : typing.Optional[str]

        longitude : typing.Optional[str]

        fov : typing.Optional[str]

        heading : typing.Optional[str]

        range : typing.Optional[str]

        width : typing.Optional[int]

        height : typing.Optional[int]

        bitrate : typing.Optional[int]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = FeedV2(
            uuid_=uuid_,
            active=active,
            alias=alias,
            url=url,
            order=order,
            mac_address=mac_address,
            rover_port=rover_port,
            ignore_embedded_klv=ignore_embedded_klv,
            source=source,
            network_timeout=network_timeout,
            buffer_time=buffer_time,
            rtsp_reliable=rtsp_reliable,
            thumbnail=thumbnail,
            classification=classification,
            latitude=latitude,
            longitude=longitude,
            fov=fov,
            heading=heading,
            range=range,
            width=width,
            height=height,
            bitrate=bitrate,
            **extra_attributes,
        )
        append_xml_child(self, "feeds", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow
