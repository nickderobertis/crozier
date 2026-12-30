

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
from .contact_api import ContactApi
from .dropfilter import Dropfilter
from .flowtag import Flowtag
from .geospatial_filter import GeospatialFilter
from .injectionfilter import Injectionfilter
from .qos import Qos
from .scrubber import Scrubber
from .streamingbroker import Streamingbroker
from .thumbnail import Thumbnail
from .urladd import Urladd


class Filter(UniversalBaseModel):
    thumbnail: typing.Optional[Thumbnail] = None
    urladd: typing.Optional[Urladd] = None
    flowtag: typing.Optional[Flowtag] = None
    streamingbroker: typing.Optional[Streamingbroker] = None
    dropfilter: typing.Optional[Dropfilter] = None
    injectionfilter: typing.Optional[Injectionfilter] = None
    scrubber: typing.Optional[Scrubber] = None
    geospatial_filter: typing_extensions.Annotated[
        typing.Optional[GeospatialFilter],
        FieldMetadata(alias="geospatialFilter"),
        pydantic.Field(alias="geospatialFilter"),
    ] = None
    qos: typing.Optional[Qos] = None
    contact_api: typing_extensions.Annotated[
        typing.Optional[typing.List[ContactApi]], FieldMetadata(alias="contactApi"), pydantic.Field(alias="contactApi")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<filter>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="filter",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[],
            content=order_xml_content(
                self._content,
                self.thumbnail,
                self.urladd,
                self.flowtag,
                self.streamingbroker,
                self.dropfilter,
                self.injectionfilter,
                self.scrubber,
                self.geospatial_filter,
                self.qos,
                self.contact_api,
            ),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        thumbnail: typing.Optional[Thumbnail] = None,
        urladd: typing.Optional[Urladd] = None,
        flowtag: typing.Optional[Flowtag] = None,
        streamingbroker: typing.Optional[Streamingbroker] = None,
        dropfilter: typing.Optional[Dropfilter] = None,
        injectionfilter: typing.Optional[Injectionfilter] = None,
        scrubber: typing.Optional[Scrubber] = None,
        geospatial_filter: typing.Optional[GeospatialFilter] = None,
        qos: typing.Optional[Qos] = None,
        contact_api: typing.Optional[typing.List[ContactApi]] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        thumbnail : typing.Optional[Thumbnail]

        urladd : typing.Optional[Urladd]

        flowtag : typing.Optional[Flowtag]

        streamingbroker : typing.Optional[Streamingbroker]

        dropfilter : typing.Optional[Dropfilter]

        injectionfilter : typing.Optional[Injectionfilter]

        scrubber : typing.Optional[Scrubber]

        geospatial_filter : typing.Optional[GeospatialFilter]

        qos : typing.Optional[Qos]

        contact_api : typing.Optional[typing.List[ContactApi]]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {},
                dict(
                    thumbnail=thumbnail,
                    urladd=urladd,
                    flowtag=flowtag,
                    streamingbroker=streamingbroker,
                    dropfilter=dropfilter,
                    injectionfilter=injectionfilter,
                    scrubber=scrubber,
                    geospatial_filter=geospatial_filter,
                    qos=qos,
                    contact_api=contact_api,
                ),
                extra_attributes,
            )
        )
        self._content.extend(
            order_xml_content(
                [],
                self.thumbnail,
                self.urladd,
                self.flowtag,
                self.streamingbroker,
                self.dropfilter,
                self.injectionfilter,
                self.scrubber,
                self.geospatial_filter,
                self.qos,
                self.contact_api,
            )
        )

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Filter:
        """
        Parses a `<filter>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "filter")
        content = xml_content(
            node,
            {
                "thumbnail": Thumbnail,
                "urladd": Urladd,
                "flowtag": Flowtag,
                "streamingbroker": Streamingbroker,
                "dropfilter": Dropfilter,
                "injectionfilter": Injectionfilter,
                "scrubber": Scrubber,
                "geospatialFilter": GeospatialFilter,
                "qos": Qos,
                "contact-api": ContactApi,
            },
        )
        model = build_xml_model(
            cls,
            dict(
                thumbnail=xml_content_item(content, (Thumbnail,)),
                urladd=xml_content_item(content, (Urladd,)),
                flowtag=xml_content_item(content, (Flowtag,)),
                streamingbroker=xml_content_item(content, (Streamingbroker,)),
                dropfilter=xml_content_item(content, (Dropfilter,)),
                injectionfilter=xml_content_item(content, (Injectionfilter,)),
                scrubber=xml_content_item(content, (Scrubber,)),
                geospatial_filter=xml_content_item(content, (GeospatialFilter,)),
                qos=xml_content_item(content, (Qos,)),
                contact_api=xml_content_items(content, (ContactApi,), optional=True),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Filter:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Filter:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Filter:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Filter:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Filter:
        """
        Adds an XML comment rendered immediately after this element (as a sibling in its parent, or after the root element) and returns this element.
        """
        self._comments_after.append(XmlComment(text))
        return self

    def append(self, child: ContactApi) -> Filter:
        """
        Appends a child element and returns this element for chaining.
        """
        append_xml_child(self, "contact_api", child)
        return self

    def add_contact_api(
        self,
        *,
        group_name: typing.Optional[str] = None,
        write_only: typing.Optional[bool] = None,
        **extra_attributes: str,
    ) -> ContactApi:
        """
        Appends a `<contact-api>` child element and returns it.

        Parameters
        ----------
        group_name : typing.Optional[str]

        write_only : typing.Optional[bool]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        child = ContactApi(group_name=group_name, write_only=write_only, **extra_attributes)
        append_xml_child(self, "contact_api", child)
        return child

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            copy_on_model_validation = "none"
            extra = pydantic.Extra.allow
