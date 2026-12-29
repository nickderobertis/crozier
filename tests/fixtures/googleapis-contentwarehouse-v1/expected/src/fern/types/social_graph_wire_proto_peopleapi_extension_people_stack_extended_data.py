

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_discovery_external_entity_key import SocialDiscoveryExternalEntityKey
from .social_graph_wire_proto_peopleapi_extension_people_stack_extended_data_family_status import (
    SocialGraphWireProtoPeopleapiExtensionPeopleStackExtendedDataFamilyStatus,
)
from .social_graph_wire_proto_peopleapi_extension_people_stack_extended_data_hide_type import (
    SocialGraphWireProtoPeopleapiExtensionPeopleStackExtendedDataHideType,
)


class SocialGraphWireProtoPeopleapiExtensionPeopleStackExtendedData(UniversalBaseModel):
    family_status: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPeopleStackExtendedDataFamilyStatus],
        FieldMetadata(alias="familyStatus"),
        pydantic.Field(
            alias="familyStatus",
            description="Whether the person is in the same family as the requesting user. Family here refers to https://families.google.com/families. This information is read from SuperGlue, and can be consumed by clients, e.g. Assistant and Photos. If this field is not set, the person is not in the user's family.",
        ),
    ] = None
    """
    Whether the person is in the same family as the requesting user. Family here refers to https://families.google.com/families. This information is read from SuperGlue, and can be consumed by clients, e.g. Assistant and Photos. If this field is not set, the person is not in the user's family.
    """

    hidden_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialDiscoveryExternalEntityKey]],
        FieldMetadata(alias="hiddenKeys"),
        pydantic.Field(
            alias="hiddenKeys",
            description="The full list of hidden keys associated with this person. These are the external equivalent to the keys stored by the ConnectionLabelService, and they can be passed to the MutateConnectionLabel endpoint to unhide this person. This field will only be set if hide_type is HIDDEN.",
        ),
    ] = None
    """
    The full list of hidden keys associated with this person. These are the external equivalent to the keys stored by the ConnectionLabelService, and they can be passed to the MutateConnectionLabel endpoint to unhide this person. This field will only be set if hide_type is HIDDEN.
    """

    hide_type: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPeopleStackExtendedDataHideType],
        FieldMetadata(alias="hideType"),
        pydantic.Field(alias="hideType", description="If this field is not set, the person is visible (implicit)."),
    ] = None
    """
    If this field is not set, the person is visible (implicit).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
