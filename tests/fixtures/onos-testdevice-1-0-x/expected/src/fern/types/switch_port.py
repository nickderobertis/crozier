

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SwitchPort(UniversalBaseModel):
    """
    A port in a switch. This demonstrates a lot advanced functionality in the ROC-GUI.
    First it is a double keyed list, with cage-number being a reference to switch-model-port
    (by leafref) but qualified further by the chosen switch port (using must rule with a
    predicate)
    The second key is a number, but is restricted by the cage-number chosen and the switch model
    through a must rule. The number cannot exceed the max-channels of the corresponding
    switch-model-port.
    The speed is restricted through a leafref, but then more specifically restricted using a must
    rule - it must be one of the leaf-list values in the corresponding switch-model-port.
    Because it is a mandadory field, it must be specified at the same time as the port is being
    created. The GUI needs to retrieve the valid set of speed options before the port exists.
    This is done through the API which is driven by the leaf-selection extension, and the
    leaf-selection-default value (used temporarily during the initial probe of what the valid
    options should be) (single)
    """

    cage_number: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="cage-number"),
        pydantic.Field(alias="cage-number", description="reference to the cage-number of the port in the switch model"),
    ]
    """
    reference to the cage-number of the port in the switch model
    """

    channel_number: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="channel-number"),
        pydantic.Field(
            alias="channel-number",
            description="reference to the channel-number of the port in the switch model.\nThe value cannot exceed the max-channels of the corresponding port in the switch-model",
        ),
    ]
    """
    reference to the channel-number of the port in the switch model.
    The value cannot exceed the max-channels of the corresponding port in the switch-model
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    long description field
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="display-name"),
        pydantic.Field(alias="display-name", description="display name to use in GUI or CLI"),
    ] = None
    """
    display name to use in GUI or CLI
    """

    speed: str = pydantic.Field()
    """
    configured port speed. Valid values must obey the leafref, and then the must rule - which
    means it can only be one of the values of the corresponding switch-model-port
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
