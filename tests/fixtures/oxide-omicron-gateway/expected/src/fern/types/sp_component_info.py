

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sp_component_presence import SpComponentPresence


class SpComponentInfo(UniversalBaseModel):
    """
    Overview of a single SP component.
    """

    capabilities: int = pydantic.Field()
    """
    `capabilities` is a bitmask; interpret it via [`gateway_messages::DeviceCapabilities`].
    """

    component: str = pydantic.Field()
    """
    The unique identifier for this component.
    """

    description: str = pydantic.Field()
    """
    A human-readable description of the component.
    """

    device: str = pydantic.Field()
    """
    The name of the physical device.
    """

    presence: SpComponentPresence = pydantic.Field()
    """
    Whether or not the component is present, to the best of the SP's ability to judge.
    """

    serial_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The component's serial number, if it has one.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
