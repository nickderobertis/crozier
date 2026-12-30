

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
    check_xml_extra_attributes,
    extra_xml_attributes,
    order_xml_content,
    parse_xml,
    serialize_xml_element,
    xml_child,
    xml_content,
    xml_content_item,
)
from .external_mission_data import ExternalMissionData
from .log_entry import LogEntry
from .map_layer import MapLayer
from .mission_change_type import MissionChangeType
from .mission_feed import MissionFeed
from .resource import Resource
from .uid_details import UidDetails


class MissionChange(UniversalBaseModel):
    is_federated_change: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isFederatedChange"), pydantic.Field(alias="isFederatedChange")
    ] = None
    type: typing.Optional[MissionChangeType] = None
    content_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="contentUid"), pydantic.Field(alias="contentUid")
    ] = None
    mission_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="missionName"), pydantic.Field(alias="missionName")
    ] = None
    mission_guid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="missionGuid"), pydantic.Field(alias="missionGuid")
    ] = None
    timestamp: typing.Optional[dt.datetime] = None
    creator_uid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="creatorUid"), pydantic.Field(alias="creatorUid")
    ] = None
    server_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="serverTime"), pydantic.Field(alias="serverTime")
    ] = None
    details: typing.Optional[UidDetails] = None
    external_data: typing_extensions.Annotated[
        typing.Optional[ExternalMissionData], FieldMetadata(alias="externalData"), pydantic.Field(alias="externalData")
    ] = None
    log_entry: typing_extensions.Annotated[
        typing.Optional[LogEntry], FieldMetadata(alias="logEntry"), pydantic.Field(alias="logEntry")
    ] = None
    map_layer: typing_extensions.Annotated[
        typing.Optional[MapLayer], FieldMetadata(alias="mapLayer"), pydantic.Field(alias="mapLayer")
    ] = None
    mission_feed: typing_extensions.Annotated[
        typing.Optional[MissionFeed], FieldMetadata(alias="missionFeed"), pydantic.Field(alias="missionFeed")
    ] = None
    content_resource: typing_extensions.Annotated[
        typing.Optional[Resource], FieldMetadata(alias="contentResource"), pydantic.Field(alias="contentResource")
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<MissionChange>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="MissionChange",
            attributes=[
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="isFederatedChange", value=self.is_federated_change),
                XmlChild(name="type", value=self.type),
                XmlChild(name="contentUid", value=self.content_uid),
                XmlChild(name="missionName", value=self.mission_name),
                XmlChild(name="missionGuid", value=self.mission_guid),
                XmlChild(name="timestamp", value=self.timestamp),
                XmlChild(name="creatorUid", value=self.creator_uid),
                XmlChild(name="serverTime", value=self.server_time),
                XmlChild(name="externalData", value=self.external_data),
                XmlChild(name="logEntry", value=self.log_entry),
                XmlChild(name="mapLayer", value=self.map_layer),
                XmlChild(name="missionFeed", value=self.mission_feed),
            ],
            content=order_xml_content(self._content, self.details, self.content_resource),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    def __init__(
        self,
        *,
        is_federated_change: typing.Optional[bool] = None,
        type: typing.Optional[MissionChangeType] = None,
        content_uid: typing.Optional[str] = None,
        mission_name: typing.Optional[str] = None,
        mission_guid: typing.Optional[str] = None,
        timestamp: typing.Optional[dt.datetime] = None,
        creator_uid: typing.Optional[str] = None,
        server_time: typing.Optional[dt.datetime] = None,
        details: typing.Optional[UidDetails] = None,
        external_data: typing.Optional[ExternalMissionData] = None,
        log_entry: typing.Optional[LogEntry] = None,
        map_layer: typing.Optional[MapLayer] = None,
        mission_feed: typing.Optional[MissionFeed] = None,
        content_resource: typing.Optional[Resource] = None,
        **extra_attributes: str,
    ) -> None:
        """
        Parameters
        ----------
        is_federated_change : typing.Optional[bool]

        type : typing.Optional[MissionChangeType]

        content_uid : typing.Optional[str]

        mission_name : typing.Optional[str]

        mission_guid : typing.Optional[str]

        timestamp : typing.Optional[dt.datetime]

        creator_uid : typing.Optional[str]

        server_time : typing.Optional[dt.datetime]

        details : typing.Optional[UidDetails]

        external_data : typing.Optional[ExternalMissionData]

        log_entry : typing.Optional[LogEntry]

        map_layer : typing.Optional[MapLayer]

        mission_feed : typing.Optional[MissionFeed]

        content_resource : typing.Optional[Resource]

        **extra_attributes : str
            Additional XML attributes not declared in the API definition.
        """
        super().__init__(
            **check_xml_extra_attributes(
                type(self),
                {},
                dict(
                    is_federated_change=is_federated_change,
                    type=type,
                    content_uid=content_uid,
                    mission_name=mission_name,
                    mission_guid=mission_guid,
                    timestamp=timestamp,
                    creator_uid=creator_uid,
                    server_time=server_time,
                    details=details,
                    external_data=external_data,
                    log_entry=log_entry,
                    map_layer=map_layer,
                    mission_feed=mission_feed,
                    content_resource=content_resource,
                ),
                extra_attributes,
            )
        )
        self._content.extend(order_xml_content([], self.details, self.content_resource))

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> MissionChange:
        """
        Parses a `<MissionChange>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "MissionChange")
        content = xml_content(
            node,
            {"Details": UidDetails, "Resource": Resource},
            skip={
                "isFederatedChange",
                "type",
                "contentUid",
                "missionName",
                "missionGuid",
                "timestamp",
                "creatorUid",
                "serverTime",
                "externalData",
                "logEntry",
                "mapLayer",
                "missionFeed",
            },
        )
        model = build_xml_model(
            cls,
            dict(
                is_federated_change=xml_child(node, {"isFederatedChange": str}),
                type=xml_child(node, {"type": str}),
                content_uid=xml_child(node, {"contentUid": str}),
                mission_name=xml_child(node, {"missionName": str}),
                mission_guid=xml_child(node, {"missionGuid": str}),
                timestamp=xml_child(node, {"timestamp": str}),
                creator_uid=xml_child(node, {"creatorUid": str}),
                server_time=xml_child(node, {"serverTime": str}),
                details=xml_content_item(content, (UidDetails,)),
                external_data=xml_child(node, {"externalData": str}),
                log_entry=xml_child(node, {"logEntry": str}),
                map_layer=xml_child(node, {"mapLayer": str}),
                mission_feed=xml_child(node, {"missionFeed": str}),
                content_resource=xml_content_item(content, (Resource,)),
            ),
            node,
            (),
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> MissionChange:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> MissionChange:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> MissionChange:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> MissionChange:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> MissionChange:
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


update_forward_refs(MissionChange)
