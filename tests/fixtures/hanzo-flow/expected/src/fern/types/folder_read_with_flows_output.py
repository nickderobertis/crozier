

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .flow_read import FlowRead


class FolderReadWithFlowsOutput(UniversalBaseModel):
    name: str
    description: typing.Optional[str] = None
    auth_settings: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Authentication settings for the folder/project
    """

    id: str
    parent_id: typing.Optional[str] = None
    flows: typing.Optional[typing.List[FlowRead]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
