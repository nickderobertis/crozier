

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_details_array import AppDetailsArray


class EligibleRolesModel(UniversalBaseModel):
    """
    Model element for details about an eligible role
    """

    arn: str = pydantic.Field()
    """
    ARN of the role
    """

    account_id: str = pydantic.Field()
    """
    Account ID of the role
    """

    account_friendly_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Account's friendly name (if known), otherwise "Unknown"
    """

    role_name: str = pydantic.Field()
    """
    Name of the role
    """

    apps: typing.Optional[AppDetailsArray] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
