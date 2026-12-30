

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_discovery_external_entity_key import SocialDiscoveryExternalEntityKey
from .social_graph_wire_proto_peopleapi_extension_people_stack_person_extended_data_birthday_status import (
    SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataBirthdayStatus,
)
from .social_graph_wire_proto_peopleapi_extension_people_stack_person_extended_data_family_status import (
    SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataFamilyStatus,
)
from .social_graph_wire_proto_peopleapi_extension_people_stack_person_extended_data_hide_type import (
    SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataHideType,
)
from .social_graph_wire_proto_peopleapi_extension_people_stack_person_extended_data_suggestion_confidence import (
    SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataSuggestionConfidence,
)


class SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedData(UniversalBaseModel):
    """
    NEXT_ID: 6
    """

    birthday_status: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataBirthdayStatus],
        FieldMetadata(alias="birthdayStatus"),
        pydantic.Field(alias="birthdayStatus", description="Whether the person has birthday field populated."),
    ] = None
    """
    Whether the person has birthday field populated.
    """

    family_status: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataFamilyStatus],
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
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataHideType],
        FieldMetadata(alias="hideType"),
        pydantic.Field(alias="hideType", description="If this field is not set, the person is visible (implicit)."),
    ] = None
    """
    If this field is not set, the person is visible (implicit).
    """

    suggestion_confidence: typing_extensions.Annotated[
        typing.Optional[SocialGraphWireProtoPeopleapiExtensionPeopleStackPersonExtendedDataSuggestionConfidence],
        FieldMetadata(alias="suggestionConfidence"),
        pydantic.Field(alias="suggestionConfidence"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
