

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


class Geocache(UniversalBaseModel):
    enable: typing.Optional[bool] = None
    connect_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="connectId"), pydantic.Field(alias="connectId")
    ] = None
    max_tiles_per_goal: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxTilesPerGoal"), pydantic.Field(alias="maxTilesPerGoal")
    ] = None
    max_size_of_cache_in_mb: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxSizeOfCacheInMb"), pydantic.Field(alias="maxSizeOfCacheInMb")
    ] = None
    cache_dir: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cacheDir"), pydantic.Field(alias="cacheDir")
    ] = None
    num_threads: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numThreads"), pydantic.Field(alias="numThreads")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<geocache>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="geocache",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enable", value=self.enable),
                XmlAttribute(name="connectId", value=self.connect_id),
                XmlAttribute(name="maxTilesPerGoal", value=self.max_tiles_per_goal),
                XmlAttribute(name="maxSizeOfCacheInMb", value=self.max_size_of_cache_in_mb),
                XmlAttribute(name="cacheDir", value=self.cache_dir),
                XmlAttribute(name="numThreads", value=self.num_threads),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Geocache:
        """
        Parses a `<geocache>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "geocache")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                enable=xml_attribute(node, "enable"),
                connect_id=xml_attribute(node, "connectId"),
                max_tiles_per_goal=xml_attribute(node, "maxTilesPerGoal"),
                max_size_of_cache_in_mb=xml_attribute(node, "maxSizeOfCacheInMb"),
                cache_dir=xml_attribute(node, "cacheDir"),
                num_threads=xml_attribute(node, "numThreads"),
            ),
            node,
            {"enable", "connectId", "maxTilesPerGoal", "maxSizeOfCacheInMb", "cacheDir", "numThreads"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Geocache:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Geocache:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Geocache:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Geocache:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Geocache:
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
