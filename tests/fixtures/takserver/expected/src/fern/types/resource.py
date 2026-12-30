

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from ..core.xml_utilities import (
    XmlChild,
    XmlComment,
    XmlContent,
    XmlElement,
    XmlNode,
    build_xml_model,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_child,
    xml_children,
    xml_content,
)


class Resource(UniversalBaseModel):
    filename: typing.Optional[str] = None
    keywords: typing.Optional[typing.List[str]] = None
    mime_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mimeType"), pydantic.Field(alias="mimeType")
    ] = None
    content_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = None
    name: typing.Optional[str] = None
    submission_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="submissionTime"), pydantic.Field(alias="submissionTime")
    ] = None
    submitter: typing.Optional[str] = None
    uid: typing.Optional[str] = None
    creator_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="creatorUid"), pydantic.Field(alias="creatorUid")
    ] = None
    hash: typing.Optional[str] = None
    size: typing.Optional[int] = None
    tool: typing.Optional[str] = None
    groups: typing.Optional[typing.List[str]] = None
    expiration: typing.Optional[int] = None
    location: typing.Optional["Point"] = None
    latitude: typing.Optional[float] = None
    longitude: typing.Optional[float] = None
    altitude: typing.Optional[float] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<Resource>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="Resource",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="filename", value=self.filename),
                XmlChild(name="keywords", value=self.keywords),
                XmlChild(name="mimeType", value=self.mime_type),
                XmlChild(name="contentType", value=self.content_type),
                XmlChild(name="name", value=self.name),
                XmlChild(name="submissionTime", value=self.submission_time),
                XmlChild(name="submitter", value=self.submitter),
                XmlChild(name="uid", value=self.uid),
                XmlChild(name="creatorUid", value=self.creator_uid),
                XmlChild(name="hash", value=self.hash),
                XmlChild(name="size", value=self.size),
                XmlChild(name="tool", value=self.tool),
                XmlChild(name="groups", value=self.groups),
                XmlChild(name="expiration", value=self.expiration),
                XmlChild(name="location", value=self.location),
                XmlChild(name="latitude", value=self.latitude),
                XmlChild(name="longitude", value=self.longitude),
                XmlChild(name="altitude", value=self.altitude),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Resource:
        """
        Parses a `<Resource>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "Resource")
        content = xml_content(
            node,
            {},
            skip={
                "filename",
                "keywords",
                "mimeType",
                "contentType",
                "name",
                "submissionTime",
                "submitter",
                "uid",
                "creatorUid",
                "hash",
                "size",
                "tool",
                "groups",
                "expiration",
                "location",
                "latitude",
                "longitude",
                "altitude",
            },
        )
        model = build_xml_model(
            cls,
            dict(
                filename=xml_child(node, {"filename": str}),
                keywords=xml_children(node, {"keywords": str}, optional=True),
                mime_type=xml_child(node, {"mimeType": str}),
                content_type=xml_child(node, {"contentType": str}),
                name=xml_child(node, {"name": str}),
                submission_time=xml_child(node, {"submissionTime": str}),
                submitter=xml_child(node, {"submitter": str}),
                uid=xml_child(node, {"uid": str}),
                creator_uid=xml_child(node, {"creatorUid": str}),
                hash=xml_child(node, {"hash": str}),
                size=xml_child(node, {"size": str}),
                tool=xml_child(node, {"tool": str}),
                groups=xml_children(node, {"groups": str}, optional=True),
                expiration=xml_child(node, {"expiration": str}),
                location=xml_child(node, {"location": str}),
                latitude=xml_child(node, {"latitude": str}),
                longitude=xml_child(node, {"longitude": str}),
                altitude=xml_child(node, {"altitude": str}),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Resource:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Resource:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Resource:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Resource:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Resource:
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


from .geometry import Geometry
from .point import Point

update_forward_refs(Resource, Geometry=Geometry, Point=Point)
