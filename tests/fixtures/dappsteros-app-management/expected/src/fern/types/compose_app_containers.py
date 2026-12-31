

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .container_summary import ContainerSummary


class ComposeAppContainers(UniversalBaseModel):
    """
    Schema for `ComposeAppContainersOK` response.
    """

    main: typing.Optional[str] = None
    containers: typing.Optional[typing.Dict[str, ContainerSummary]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
