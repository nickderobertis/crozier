

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lead_created_event_data_click import LeadCreatedEventDataClick
from .lead_created_event_data_customer import LeadCreatedEventDataCustomer
from .lead_created_event_data_link import LeadCreatedEventDataLink


class LeadCreatedEventData(UniversalBaseModel):
    event_name: typing_extensions.Annotated[str, FieldMetadata(alias="eventName"), pydantic.Field(alias="eventName")]
    customer: LeadCreatedEventDataCustomer
    click: LeadCreatedEventDataClick
    link: LeadCreatedEventDataLink

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
