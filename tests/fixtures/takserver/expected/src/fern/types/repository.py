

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
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_attribute,
    xml_content,
    xml_content_item,
)
from .connection import Connection


class Repository(UniversalBaseModel):
    connection: Connection
    enable: typing.Optional[bool] = None
    num_db_connections: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numDbConnections"), pydantic.Field(alias="numDbConnections")
    ] = None
    connection_pool_auto_size: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="connectionPoolAutoSize"),
        pydantic.Field(alias="connectionPoolAutoSize"),
    ] = None
    primary_key_batch_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="primaryKeyBatchSize"), pydantic.Field(alias="primaryKeyBatchSize")
    ] = None
    insertion_batch_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="insertionBatchSize"), pydantic.Field(alias="insertionBatchSize")
    ] = None
    archive: typing.Optional[bool] = None
    iconset_dir: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="iconsetDir"), pydantic.Field(alias="iconsetDir")
    ] = None
    enable_callsign_audit: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableCallsignAudit"), pydantic.Field(alias="enableCallsignAudit")
    ] = None
    contact_cache_max_clear_rate_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contactCacheMaxClearRateSeconds"),
        pydantic.Field(alias="contactCacheMaxClearRateSeconds"),
    ] = None
    db_timeout_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="dbTimeoutMs"), pydantic.Field(alias="dbTimeoutMs")
    ] = None
    db_connection_max_lifetime_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dbConnectionMaxLifetimeMs"),
        pydantic.Field(alias="dbConnectionMaxLifetimeMs"),
    ] = None
    db_connection_max_idle_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dbConnectionMaxIdleMs"),
        pydantic.Field(alias="dbConnectionMaxIdleMs"),
    ] = None
    pool_scale_factor: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="poolScaleFactor"), pydantic.Field(alias="poolScaleFactor")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<repository>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="repository",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="enable", value=self.enable),
                XmlAttribute(name="numDbConnections", value=self.num_db_connections),
                XmlAttribute(name="connectionPoolAutoSize", value=self.connection_pool_auto_size),
                XmlAttribute(name="primaryKeyBatchSize", value=self.primary_key_batch_size),
                XmlAttribute(name="insertionBatchSize", value=self.insertion_batch_size),
                XmlAttribute(name="archive", value=self.archive),
                XmlAttribute(name="iconsetDir", value=self.iconset_dir),
                XmlAttribute(name="enableCallsignAudit", value=self.enable_callsign_audit),
                XmlAttribute(name="contactCacheMaxClearRateSeconds", value=self.contact_cache_max_clear_rate_seconds),
                XmlAttribute(name="dbTimeoutMs", value=self.db_timeout_ms),
                XmlAttribute(name="dbConnectionMaxLifetimeMs", value=self.db_connection_max_lifetime_ms),
                XmlAttribute(name="dbConnectionMaxIdleMs", value=self.db_connection_max_idle_ms),
                XmlAttribute(name="poolScaleFactor", value=self.pool_scale_factor),
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content, self.connection),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        connection: Connection,
        enable: typing.Optional[bool] = None,
        num_db_connections: typing.Optional[int] = None,
        connection_pool_auto_size: typing.Optional[bool] = None,
        primary_key_batch_size: typing.Optional[int] = None,
        insertion_batch_size: typing.Optional[int] = None,
        archive: typing.Optional[bool] = None,
        iconset_dir: typing.Optional[str] = None,
        enable_callsign_audit: typing.Optional[bool] = None,
        contact_cache_max_clear_rate_seconds: typing.Optional[int] = None,
        db_timeout_ms: typing.Optional[int] = None,
        db_connection_max_lifetime_ms: typing.Optional[int] = None,
        db_connection_max_idle_ms: typing.Optional[int] = None,
        pool_scale_factor: typing.Optional[int] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        connection : Connection

        enable : typing.Optional[bool]

        num_db_connections : typing.Optional[int]

        connection_pool_auto_size : typing.Optional[bool]

        primary_key_batch_size : typing.Optional[int]

        insertion_batch_size : typing.Optional[int]

        archive : typing.Optional[bool]

        iconset_dir : typing.Optional[str]

        enable_callsign_audit : typing.Optional[bool]

        contact_cache_max_clear_rate_seconds : typing.Optional[int]

        db_timeout_ms : typing.Optional[int]

        db_connection_max_lifetime_ms : typing.Optional[int]

        db_connection_max_idle_ms : typing.Optional[int]

        pool_scale_factor : typing.Optional[int]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {
                    "numDbConnections": "num_db_connections",
                    "connectionPoolAutoSize": "connection_pool_auto_size",
                    "primaryKeyBatchSize": "primary_key_batch_size",
                    "insertionBatchSize": "insertion_batch_size",
                    "iconsetDir": "iconset_dir",
                    "enableCallsignAudit": "enable_callsign_audit",
                    "contactCacheMaxClearRateSeconds": "contact_cache_max_clear_rate_seconds",
                    "dbTimeoutMs": "db_timeout_ms",
                    "dbConnectionMaxLifetimeMs": "db_connection_max_lifetime_ms",
                    "dbConnectionMaxIdleMs": "db_connection_max_idle_ms",
                    "poolScaleFactor": "pool_scale_factor",
                },
                dict(
                    connection=connection,
                    enable=enable,
                    num_db_connections=num_db_connections,
                    connection_pool_auto_size=connection_pool_auto_size,
                    primary_key_batch_size=primary_key_batch_size,
                    insertion_batch_size=insertion_batch_size,
                    archive=archive,
                    iconset_dir=iconset_dir,
                    enable_callsign_audit=enable_callsign_audit,
                    contact_cache_max_clear_rate_seconds=contact_cache_max_clear_rate_seconds,
                    db_timeout_ms=db_timeout_ms,
                    db_connection_max_lifetime_ms=db_connection_max_lifetime_ms,
                    db_connection_max_idle_ms=db_connection_max_idle_ms,
                    pool_scale_factor=pool_scale_factor,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.connection))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Repository:
        """
        Parses a `<repository>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "repository")
        content = xml_content(node, {"connection": Connection})
        model = build_xml_model(
            cls,
            dict(
                connection=xml_content_item(content, (Connection,)),
                enable=xml_attribute(node, "enable"),
                num_db_connections=xml_attribute(node, "numDbConnections"),
                connection_pool_auto_size=xml_attribute(node, "connectionPoolAutoSize"),
                primary_key_batch_size=xml_attribute(node, "primaryKeyBatchSize"),
                insertion_batch_size=xml_attribute(node, "insertionBatchSize"),
                archive=xml_attribute(node, "archive"),
                iconset_dir=xml_attribute(node, "iconsetDir"),
                enable_callsign_audit=xml_attribute(node, "enableCallsignAudit"),
                contact_cache_max_clear_rate_seconds=xml_attribute(node, "contactCacheMaxClearRateSeconds"),
                db_timeout_ms=xml_attribute(node, "dbTimeoutMs"),
                db_connection_max_lifetime_ms=xml_attribute(node, "dbConnectionMaxLifetimeMs"),
                db_connection_max_idle_ms=xml_attribute(node, "dbConnectionMaxIdleMs"),
                pool_scale_factor=xml_attribute(node, "poolScaleFactor"),
            ),
            node,
            {
                "enable",
                "numDbConnections",
                "connectionPoolAutoSize",
                "primaryKeyBatchSize",
                "insertionBatchSize",
                "archive",
                "iconsetDir",
                "enableCallsignAudit",
                "contactCacheMaxClearRateSeconds",
                "dbTimeoutMs",
                "dbConnectionMaxLifetimeMs",
                "dbConnectionMaxIdleMs",
                "poolScaleFactor",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Repository:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Repository:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Repository:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Repository:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Repository:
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
