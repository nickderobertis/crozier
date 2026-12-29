

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .simplified_api_request_input_type import SimplifiedApiRequestInputType
from .simplified_api_request_output_type import SimplifiedApiRequestOutputType
from .tweaks import Tweaks


class SimplifiedApiRequest(UniversalBaseModel):
    input_value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The input value
    """

    input_type: typing.Optional[SimplifiedApiRequestInputType] = pydantic.Field(default=None)
    """
    The input type
    """

    output_type: typing.Optional[SimplifiedApiRequestOutputType] = pydantic.Field(default=None)
    """
    The output type
    """

    output_component: typing.Optional[str] = pydantic.Field(default=None)
    """
    If there are multiple output components, you can specify the component to get the output from.
    """

    tweaks: typing.Optional[Tweaks] = pydantic.Field(default=None)
    """
    The tweaks
    """

    session_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The session id
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
