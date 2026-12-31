

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_add_ons_item import ConfigurationAddOnsItem
from .configuration_logic_configuration import ConfigurationLogicConfiguration
from .identifier import Identifier
from .uuid_ import Uuid


class Configuration(UniversalBaseModel):
    """
    Configuration of automation.
    """

    add_ons: typing_extensions.Annotated[
        typing.Optional[typing.List[ConfigurationAddOnsItem]],
        FieldMetadata(alias="addOns"),
        pydantic.Field(
            alias="addOns",
            description="AddOns provide additional information to extend the behavior of automations by different parameters.",
        ),
    ] = None
    """
    AddOns provide additional information to extend the behavior of automations by different parameters.
    """

    automation_guid: typing_extensions.Annotated[
        typing.Optional[Uuid], FieldMetadata(alias="automationGuid"), pydantic.Field(alias="automationGuid")
    ] = None
    input_characteristic_identifier: typing_extensions.Annotated[
        typing.Optional[Identifier],
        FieldMetadata(alias="inputCharacteristicIdentifier"),
        pydantic.Field(alias="inputCharacteristicIdentifier"),
    ] = None
    input_device_guid: typing_extensions.Annotated[
        typing.Optional[Uuid], FieldMetadata(alias="inputDeviceGuid"), pydantic.Field(alias="inputDeviceGuid")
    ] = None
    logic: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable designator for a behavior between an input device and an output device.
    """

    logic_configuration: typing_extensions.Annotated[
        typing.Optional[ConfigurationLogicConfiguration],
        FieldMetadata(alias="logicConfiguration"),
        pydantic.Field(alias="logicConfiguration", description="Depends on the selected logic"),
    ] = None
    """
    Depends on the selected logic
    """

    output_characteristic_identifier: typing_extensions.Annotated[
        typing.Optional[Identifier],
        FieldMetadata(alias="outputCharacteristicIdentifier"),
        pydantic.Field(alias="outputCharacteristicIdentifier"),
    ] = None
    output_device_guid: typing_extensions.Annotated[
        typing.Optional[Uuid], FieldMetadata(alias="outputDeviceGuid"), pydantic.Field(alias="outputDeviceGuid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
