

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .switch_model_attribute_list import SwitchModelAttributeList
from .switch_model_port_list import SwitchModelPortList


class SwitchModel(UniversalBaseModel):
    """
    A model of switch - here the switch models are like a library of preconfigured switch.
    They are referred to by the 'switch' instances, and give a template of ports and port speeds
    that may be used when configuring switches.
    Here we give it a description and a display-name, and also a map of attributes that
    may be used to arbitarilily assign values at runtime (single)
    """

    attribute: typing.Optional[SwitchModelAttributeList] = None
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

    port: typing.Optional[SwitchModelPortList] = None
    switch_model_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="switch-model-id"),
        pydantic.Field(alias="switch-model-id", description="unique identifier for the switch"),
    ]
    """
    unique identifier for the switch
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
