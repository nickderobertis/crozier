

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .application_template_create_request_application import ApplicationTemplateCreateRequestApplication
from .application_template_create_request_variables_item import ApplicationTemplateCreateRequestVariablesItem


class ApplicationTemplateCreateRequest(UniversalBaseModel):
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    variables: typing.Optional[typing.List[ApplicationTemplateCreateRequestVariablesItem]] = None
    application: typing.Optional[ApplicationTemplateCreateRequestApplication] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
