

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_contentwarehouse_v1initialize_project_response_state import (
    GoogleCloudContentwarehouseV1InitializeProjectResponseState,
)


class GoogleCloudContentwarehouseV1InitializeProjectResponse(UniversalBaseModel):
    """
    Response message for projectService.InitializeProject
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    The message of the project initialization process.
    """

    state: typing.Optional[GoogleCloudContentwarehouseV1InitializeProjectResponseState] = pydantic.Field(default=None)
    """
    The state of the project initialization process.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
