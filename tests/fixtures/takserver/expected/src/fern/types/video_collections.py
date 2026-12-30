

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
    append_xml_child,
    build_xml_model,
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_content,
    xml_content_items,
)
from .video_connection import VideoConnection


class VideoCollections(UniversalBaseModel):
    video_connections: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoConnection]],
        FieldMetadata(alias="videoConnections"),
        pydantic.Field(alias="videoConnections"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<videoCollections>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="videoCollections",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content, self.video_connections),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self, *, video_connections: typing.Optional[typing.List[VideoConnection]] = None, **extra_attributes: str
    ) -> None:
        """
        Parameters
        ----------
        video_connections : typing.Optional[typing.List[VideoConnection]]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(type(self), {}, dict(video_connections=video_connections), extra_attributes)
        )
        self._content.extend(order_xml_content([], self.video_connections))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> VideoCollections:
        """
        Parses a `<videoCollections>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "videoCollections")
        content = xml_content(node, {"videoCollection": VideoConnection})
        model = build_xml_model(
            cls,
            dict(
                video_connections=xml_content_items(content, (VideoConnection,), optional=True),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> VideoCollections:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> VideoCollections:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> VideoCollections:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> VideoCollections:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> VideoCollections:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: VideoConnection) -> VideoCollections:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "video_connections", child)
        return self

    def video_collection(
        self,
        *,
        active: typing.Optional[bool] = None,
        alias: typing.Optional[str] = None,
        thumbnail: typing.Optional[str] = None,
        classification: typing.Optional[str] = None,
        uuid_: typing.Optional[str] = None,
        **extra_attributes: str,
    ) -> VideoConnection:
        """
        Appends a `<videoCollection>` child element and returns it.

        Parameters
        ----------
        active : typing.Optional[bool]

        alias : typing.Optional[str]

        thumbnail : typing.Optional[str]

        classification : typing.Optional[str]

        uuid_ : typing.Optional[str]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = VideoConnection(
            active=active,
            alias=alias,
            thumbnail=thumbnail,
            classification=classification,
            uuid_=uuid_,
            feeds=None,
            **extra_attributes,
        )
        append_xml_child(self, "video_connections", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow
