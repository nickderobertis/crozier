

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UiWidget(UniversalBaseModel):
    """
    Rendering metadata for a UI widget associated with an event.

    When present on an Event.actions, the UI renders the widget using the
    specified provider's renderer component.
    """

    id: str
    provider: str
    payload: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
