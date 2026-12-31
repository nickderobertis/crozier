

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lead_event_click import LeadEventClick
from .lead_event_customer import LeadEventCustomer
from .lead_event_event import LeadEventEvent
from .lead_event_link import LeadEventLink


class LeadEvent(UniversalBaseModel):
    event: LeadEventEvent
    timestamp: typing.Optional[str] = None
    event_id: typing_extensions.Annotated[str, FieldMetadata(alias="eventId"), pydantic.Field(alias="eventId")]
    event_name: typing_extensions.Annotated[str, FieldMetadata(alias="eventName"), pydantic.Field(alias="eventName")]
    click: LeadEventClick
    link: LeadEventLink
    customer: LeadEventCustomer
    click_id: str = pydantic.Field()
    """
    Deprecated. Use `click.id` instead.
    """

    link_id: str = pydantic.Field()
    """
    Deprecated. Use `link.id` instead.
    """

    domain: str = pydantic.Field()
    """
    Deprecated. Use `link.domain` instead.
    """

    key: str = pydantic.Field()
    """
    Deprecated. Use `link.key` instead.
    """

    url: str = pydantic.Field()
    """
    Deprecated. Use `click.url` instead.
    """

    continent: str = pydantic.Field()
    """
    Deprecated. Use `click.continent` instead.
    """

    country: str = pydantic.Field()
    """
    Deprecated. Use `click.country` instead.
    """

    city: str = pydantic.Field()
    """
    Deprecated. Use `click.city` instead.
    """

    device: str = pydantic.Field()
    """
    Deprecated. Use `click.device` instead.
    """

    browser: str = pydantic.Field()
    """
    Deprecated. Use `click.browser` instead.
    """

    os: str = pydantic.Field()
    """
    Deprecated. Use `click.os` instead.
    """

    qr: float = pydantic.Field()
    """
    Deprecated. Use `click.qr` instead.
    """

    ip: str = pydantic.Field()
    """
    Deprecated. Use `click.ip` instead.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
