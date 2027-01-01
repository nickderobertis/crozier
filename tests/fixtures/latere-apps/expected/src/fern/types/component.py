

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .component_kind import ComponentKind
from .component_status import ComponentStatus


class Component(UniversalBaseModel):
    kind: ComponentKind
    name: str
    route: str = pydantic.Field()
    """
    The path prefix the component serves; empty for a component that serves none.
    """

    status: ComponentStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
