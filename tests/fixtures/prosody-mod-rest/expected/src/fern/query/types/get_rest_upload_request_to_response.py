

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...core.xml_utilities import (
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
from ...types.from_ import From
from ...types.id import Id
from ...types.to import To
from ...types.upload_slot import UploadSlot
from .get_rest_upload_request_to_response_kind import GetRestUploadRequestToResponseKind
from .get_rest_upload_request_to_response_type import GetRestUploadRequestToResponseType


class GetRestUploadRequestToResponse(UniversalBaseModel):
    kind: typing.Optional[GetRestUploadRequestToResponseKind] = None
    type: typing.Optional[GetRestUploadRequestToResponseType] = None
    to: typing.Optional[To] = None
    from_: typing_extensions.Annotated[
        typing.Optional[From], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    id: typing.Optional[Id] = None
    upload_slot: typing.Optional[UploadSlot] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<iq>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="iq",
            attributes=[
                XmlAttribute(name="type", value=self.type),
                XmlAttribute(name="to", value=self.to),
                XmlAttribute(name="from", value=self.from_),
                XmlAttribute(name="id", value=self.id),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="kind", value=self.kind),
            ],
            content=order_xml_content(self._content, self.upload_slot),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        kind: typing.Optional[GetRestUploadRequestToResponseKind] = None,
        type: typing.Optional[GetRestUploadRequestToResponseType] = None,
        to: typing.Optional[To] = None,
        from_: typing.Optional[From] = None,
        id: typing.Optional[Id] = None,
        upload_slot: typing.Optional[UploadSlot] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        kind : typing.Optional[GetRestUploadRequestToResponseKind]

        type : typing.Optional[GetRestUploadRequestToResponseType]

        to : typing.Optional[To]

        from_ : typing.Optional[From]

        id : typing.Optional[Id]

        upload_slot : typing.Optional[UploadSlot]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {"from": "from_"},
                dict(kind=kind, type=type, to=to, from_=from_, id=id, upload_slot=upload_slot),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.upload_slot))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> GetRestUploadRequestToResponse:
        """
        Parses a `<iq>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "iq")
        content = xml_content(node, {"slot": UploadSlot}, skip={"kind"})
        model = build_xml_model(
            cls,
            dict(
                kind=xml_child(node, {"kind": str}),
                type=xml_attribute(node, "type"),
                to=xml_attribute(node, "to"),
                from_=xml_attribute(node, "from"),
                id=xml_attribute(node, "id"),
                upload_slot=xml_content_item(content, (UploadSlot,)),
            ),
            node,
            {"type", "to", "from", "id"},
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> GetRestUploadRequestToResponse:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> GetRestUploadRequestToResponse:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> GetRestUploadRequestToResponse:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> GetRestUploadRequestToResponse:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> GetRestUploadRequestToResponse:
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
