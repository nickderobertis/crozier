

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .definitions_sub_reasons_list import DefinitionsSubReasonsList
from .service_details_service_started import ServiceDetailsServiceStarted


class ServiceDetails(UniversalBaseModel):
    """
    The service details.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The service description.
    """

    service_started: typing.Optional[ServiceDetailsServiceStarted] = pydantic.Field(default=None)
    """
    Indicates whether the service was started or cancelled.
    """

    note: typing.Optional[str] = pydantic.Field(default=None)
    """
    The customer specified note about the service usage.
    """

    sub_reasons: typing.Optional[DefinitionsSubReasonsList] = None
    purchase_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL of the merchant or marketplace site where the customer purchased the service.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
