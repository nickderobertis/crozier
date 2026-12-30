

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
    xml_content_item,
    xml_content_items,
)
from .mission_tls import MissionTls
from .tls import Tls


class Security(UniversalBaseModel):
    tls: typing.Optional[Tls] = None
    mission_tls: typing_extensions.Annotated[
        typing.Optional[typing.List[MissionTls]], FieldMetadata(alias="missionTls"), pydantic.Field(alias="missionTls")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<security>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="security",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(self._content, self.tls, self.mission_tls),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        tls: typing.Optional[Tls] = None,
        mission_tls: typing.Optional[typing.List[MissionTls]] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        tls : typing.Optional[Tls]

        mission_tls : typing.Optional[typing.List[MissionTls]]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(type(self), {}, dict(tls=tls, mission_tls=mission_tls), extra_attributes)
        )
        self._content.extend(order_xml_content([], self.tls, self.mission_tls))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Security:
        """
        Parses a `<security>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "security")
        content = xml_content(node, {"tls": Tls, "missionTls": MissionTls})
        model = build_xml_model(
            cls,
            dict(
                tls=xml_content_item(content, (Tls,)),
                mission_tls=xml_content_items(content, (MissionTls,), optional=True),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Security:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Security:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Security:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Security:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Security:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: MissionTls) -> Security:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "mission_tls", child)
        return self

    def add_mission_tls(
        self,
        *,
        keystore: typing.Optional[str] = None,
        keystore_file: typing.Optional[str] = None,
        keystore_pass: typing.Optional[str] = None,
        **extra_attributes: str,
    ) -> MissionTls:
        """
        Appends a `<missionTls>` child element and returns it.

        Parameters
        ----------
        keystore : typing.Optional[str]

        keystore_file : typing.Optional[str]

        keystore_pass : typing.Optional[str]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = MissionTls(
            keystore=keystore, keystore_file=keystore_file, keystore_pass=keystore_pass, **extra_attributes
        )
        append_xml_child(self, "mission_tls", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow
