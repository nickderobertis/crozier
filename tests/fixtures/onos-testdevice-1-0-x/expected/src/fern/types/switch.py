

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .switch_attribute_list import SwitchAttributeList
from .switch_port_list import SwitchPortList
from .switch_state import SwitchState


class Switch(UniversalBaseModel):
    """
    A managed device in the fabric - this is an example of a top level list with a double keyed sublist (port).
    For some extra complexity the switch is leaf-reffed to switch-model which restricts the choice of port.
    Additionally the choice of switch-model and port restrict the port-speed that can be chosen.
    The leaf refs alone do not give enough restriction on the port selection (as they can't contain
    predicates) and so an additonal must rule is given that enforces the predicate.
    As a helper to the ROC-GUI the `leaf-selection` extension is given in this case to select
    valid options for enumerated values in the context of a predicate (single)
    """

    attribute: typing.Optional[SwitchAttributeList] = None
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

    host_local_agent: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="host-local-agent"),
        pydantic.Field(alias="host-local-agent", description="local agent URI"),
    ] = None
    """
    local agent URI
    """

    model_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="model-id"), pydantic.Field(alias="model-id", description="link to switch model")
    ]
    """
    link to switch model
    """

    port: typing.Optional[SwitchPortList] = None
    state: typing.Optional[SwitchState] = None
    switch_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="switch-id"),
        pydantic.Field(alias="switch-id", description="unique identifier for the switch"),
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
