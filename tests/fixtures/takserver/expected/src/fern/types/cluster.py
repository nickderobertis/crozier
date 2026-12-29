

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


class Cluster(UniversalBaseModel):
    enabled: typing.Optional[bool] = None
    nats_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="natsURL"), pydantic.Field(alias="natsURL")
    ] = None
    nats_cluster_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="natsClusterID"), pydantic.Field(alias="natsClusterID")
    ] = None
    kubernetes: typing.Optional[bool] = None
    cache_config: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="cacheConfig"), pydantic.Field(alias="cacheConfig")
    ] = None
    metrics_interval_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="metricsIntervalSeconds"),
        pydantic.Field(alias="metricsIntervalSeconds"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<cluster>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="cluster",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enabled", value=self.enabled),
                XmlAttribute(name="natsURL", value=self.nats_url),
                XmlAttribute(name="natsClusterID", value=self.nats_cluster_id),
                XmlAttribute(name="kubernetes", value=self.kubernetes),
                XmlAttribute(name="cacheConfig", value=self.cache_config),
                XmlAttribute(name="metricsIntervalSeconds", value=self.metrics_interval_seconds),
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
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Cluster:
        """
        Parses a `<cluster>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "cluster")
        content = xml_content(node, {})
        model = build_xml_model(
            cls,
            dict(
                enabled=xml_attribute(node, "enabled"),
                nats_url=xml_attribute(node, "natsURL"),
                nats_cluster_id=xml_attribute(node, "natsClusterID"),
                kubernetes=xml_attribute(node, "kubernetes"),
                cache_config=xml_attribute(node, "cacheConfig"),
                metrics_interval_seconds=xml_attribute(node, "metricsIntervalSeconds"),
            ),
            node,
            {"enabled", "natsURL", "natsClusterID", "kubernetes", "cacheConfig", "metricsIntervalSeconds"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Cluster:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Cluster:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Cluster:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Cluster:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Cluster:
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
