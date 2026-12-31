

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .application_template_get_response_application import ApplicationTemplateGetResponseApplication


class ApplicationTemplateGetResponse(UniversalBaseModel):
    id: typing.Optional[float] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    application: typing.Optional[ApplicationTemplateGetResponseApplication] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
