

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from ..core.xml_utilities import (
    XmlAttribute,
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
    xml_attribute,
    xml_child,
    xml_children,
    xml_content,
)
from .federate import Federate
from .federate_ca import FederateCa
from .federation_outgoing import FederationOutgoing
from .federation_server import FederationServer
from .file_filter import FileFilter
from .mission_disruption_tolerance import MissionDisruptionTolerance


class Federation(UniversalBaseModel):
    federation_server: typing_extensions.Annotated[
        typing.Optional[FederationServer],
        FieldMetadata(alias="federationServer"),
        pydantic.Field(alias="federationServer"),
    ] = None
    federation_outgoing: typing_extensions.Annotated[
        typing.Optional[typing.List[FederationOutgoing]],
        FieldMetadata(alias="federationOutgoing"),
        pydantic.Field(alias="federationOutgoing"),
    ] = None
    mission_disruption_tolerance: typing_extensions.Annotated[
        typing.Optional[MissionDisruptionTolerance],
        FieldMetadata(alias="missionDisruptionTolerance"),
        pydantic.Field(alias="missionDisruptionTolerance"),
    ] = None
    federate: typing.Optional[typing.List[Federate]] = None
    file_filter: typing_extensions.Annotated[
        FileFilter, FieldMetadata(alias="fileFilter"), pydantic.Field(alias="fileFilter")
    ]
    federate_ca: typing_extensions.Annotated[
        typing.Optional[typing.List[FederateCa]], FieldMetadata(alias="federateCA"), pydantic.Field(alias="federateCA")
    ] = None
    allow_duplicate: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowDuplicate"), pydantic.Field(alias="allowDuplicate")
    ] = None
    allow_federated_delete: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="allowFederatedDelete"), pydantic.Field(alias="allowFederatedDelete")
    ] = None
    allow_mission_federation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowMissionFederation"),
        pydantic.Field(alias="allowMissionFederation"),
    ] = None
    allow_data_feed_federation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowDataFeedFederation"),
        pydantic.Field(alias="allowDataFeedFederation"),
    ] = None
    enable_mission_federation_disruption_tolerance: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableMissionFederationDisruptionTolerance"),
        pydantic.Field(alias="enableMissionFederationDisruptionTolerance"),
    ] = None
    mission_federation_disruption_tolerance_recency_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="missionFederationDisruptionToleranceRecencySeconds"),
        pydantic.Field(alias="missionFederationDisruptionToleranceRecencySeconds"),
    ] = None
    federate_only_public_missions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="federateOnlyPublicMissions"),
        pydantic.Field(alias="federateOnlyPublicMissions"),
    ] = None
    enable_federation: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="enableFederation"), pydantic.Field(alias="enableFederation")
    ] = None
    enable_data_package_and_mission_file_filter: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableDataPackageAndMissionFileFilter"),
        pydantic.Field(alias="enableDataPackageAndMissionFileFilter"),
    ] = None
    _content: typing.List[XmlContent] = pydantic.PrivateAttr(default_factory=list)
    _comments_before: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)
    _comments_after: typing.List[XmlComment] = pydantic.PrivateAttr(default_factory=list)

    def to_xml(self, *, xml_declaration: bool = True) -> str:
        """
        Serializes this object as a `<federation>` XML element, prefixed with the XML declaration unless `xml_declaration` is False.
        """
        return serialize_xml_element(
            name="federation",
            namespace="http://bbn.com/marti/xml/config",
            attributes=[
                XmlAttribute(name="allowDuplicate", value=self.allow_duplicate),
                XmlAttribute(name="allowFederatedDelete", value=self.allow_federated_delete),
                XmlAttribute(name="allowMissionFederation", value=self.allow_mission_federation),
                XmlAttribute(name="allowDataFeedFederation", value=self.allow_data_feed_federation),
                XmlAttribute(
                    name="enableMissionFederationDisruptionTolerance",
                    value=self.enable_mission_federation_disruption_tolerance,
                ),
                XmlAttribute(
                    name="missionFederationDisruptionToleranceRecencySeconds",
                    value=self.mission_federation_disruption_tolerance_recency_seconds,
                ),
                XmlAttribute(name="federateOnlyPublicMissions", value=self.federate_only_public_missions),
                XmlAttribute(name="enableFederation", value=self.enable_federation),
                XmlAttribute(
                    name="enableDataPackageAndMissionFileFilter", value=self.enable_data_package_and_mission_file_filter
                ),
                *extra_xml_attributes(self),
            ],
            children=[
                XmlChild(name="federationServer", value=self.federation_server),
                XmlChild(name="federation-outgoing", value=self.federation_outgoing),
                XmlChild(name="missionDisruptionTolerance", value=self.mission_disruption_tolerance),
                XmlChild(name="federate", value=self.federate),
                XmlChild(name="fileFilter", value=self.file_filter),
                XmlChild(name="federateCA", value=self.federate_ca),
            ],
            content=order_xml_content(self._content),
            comments_before=self._comments_before,
            comments_after=self._comments_after,
            xml_declaration=xml_declaration,
        )

    def __str__(self) -> str:
        return self.to_xml()

    @classmethod
    def from_xml(cls, xml: typing.Union[str, XmlNode]) -> Federation:
        """
        Parses a `<federation>` XML element from a document string or a parsed node.

        Raises `ValueError` for malformed XML, an unexpected root element or invalid values. Unknown attributes are kept as extra attributes; text segments and child elements (declared or not) are preserved in document order.
        """
        node = parse_xml(xml, "federation")
        content = xml_content(
            node,
            {},
            skip={
                "federationServer",
                "federation-outgoing",
                "missionDisruptionTolerance",
                "federate",
                "fileFilter",
                "federateCA",
            },
        )
        model = build_xml_model(
            cls,
            dict(
                federation_server=xml_child(node, {"federationServer": str}),
                federation_outgoing=xml_children(node, {"federation-outgoing": str}, optional=True),
                mission_disruption_tolerance=xml_child(node, {"missionDisruptionTolerance": str}),
                federate=xml_children(node, {"federate": str}, optional=True),
                file_filter=xml_child(node, {"fileFilter": str}),
                federate_ca=xml_children(node, {"federateCA": str}, optional=True),
                allow_duplicate=xml_attribute(node, "allowDuplicate"),
                allow_federated_delete=xml_attribute(node, "allowFederatedDelete"),
                allow_mission_federation=xml_attribute(node, "allowMissionFederation"),
                allow_data_feed_federation=xml_attribute(node, "allowDataFeedFederation"),
                enable_mission_federation_disruption_tolerance=xml_attribute(
                    node, "enableMissionFederationDisruptionTolerance"
                ),
                mission_federation_disruption_tolerance_recency_seconds=xml_attribute(
                    node, "missionFederationDisruptionToleranceRecencySeconds"
                ),
                federate_only_public_missions=xml_attribute(node, "federateOnlyPublicMissions"),
                enable_federation=xml_attribute(node, "enableFederation"),
                enable_data_package_and_mission_file_filter=xml_attribute(
                    node, "enableDataPackageAndMissionFileFilter"
                ),
            ),
            node,
            {
                "allowDuplicate",
                "allowFederatedDelete",
                "allowMissionFederation",
                "allowDataFeedFederation",
                "enableMissionFederationDisruptionTolerance",
                "missionFederationDisruptionToleranceRecencySeconds",
                "federateOnlyPublicMissions",
                "enableFederation",
                "enableDataPackageAndMissionFileFilter",
            },
        )
        model._content[:] = content
        return model

    def add_child(self, child: XmlElement) -> Federation:
        """
        Appends an arbitrary child element (one the schema does not define) after the content added so far and returns this element.
        """
        self._content.append(child)
        return self

    def add_text(self, text: str) -> Federation:
        """
        Appends a text segment after the children added so far and returns this element, so text and child elements can be interleaved.
        """
        self._content.append(text)
        return self

    def comment(self, text: str) -> Federation:
        """
        Appends an XML comment (`<!--text-->`) inside this element, after the content added so far, and returns this element.
        """
        self._content.append(XmlComment(text))
        return self

    def comment_before(self, text: str) -> Federation:
        """
        Adds an XML comment rendered immediately before this element (as a sibling in its parent, or before the root element) and returns this element.
        """
        self._comments_before.append(XmlComment(text))
        return self

    def comment_after(self, text: str) -> Federation:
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


update_forward_refs(Federation)
