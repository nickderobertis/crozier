

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.xml_utilities import (
    XmlAttribute,
    XmlChild,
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
    xml_child,
    xml_content,
    xml_content_item,
)
from .dataform import Dataform
from .rsm import Rsm


class ArchiveQuery(UniversalBaseModel):
    queryid: typing.Optional[str] = None
    page: typing.Optional[Rsm] = None
    form: typing.Optional[Dataform] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<query>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="query",
            namespace="urn:xmpp:mam:2",
            attributes=[
                XmlAttribute(name="queryid", value=self.queryid),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="form", value=self.form),
            ],
            content=order_xml_content(self._content, self.page),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        queryid: typing.Optional[str] = None,
        page: typing.Optional[Rsm] = None,
        form: typing.Optional[Dataform] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        queryid : typing.Optional[str]

        page : typing.Optional[Rsm]

        form : typing.Optional[Dataform]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(type(self), {}, dict(queryid=queryid, page=page, form=form), extra_attributes)
        )
        self._content.extend(order_xml_content([], self.page))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> ArchiveQuery:
        """
        Parses a `<query>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "query")
        content = xml_content(node, {"set": Rsm}, skip={"form"})
        model = build_xml_model(
            cls,
            dict(
                queryid=xml_attribute(node, "queryid"),
                page=xml_content_item(content, (Rsm,)),
                form=xml_child(node, {"form": str}),
            ),
            node,
            {"queryid"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> ArchiveQuery:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> ArchiveQuery:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> ArchiveQuery:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> ArchiveQuery:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> ArchiveQuery:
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
