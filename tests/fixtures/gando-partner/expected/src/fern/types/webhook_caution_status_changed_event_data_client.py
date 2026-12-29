

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebhookCautionStatusChangedEventDataClient(UniversalBaseModel):
    """
    Client information if a client is attached to the deposit
    """

    id: str = pydantic.Field()
    """
    Client unique identifier
    """

    email: str = pydantic.Field()
    """
    Client email
    """

    first_name: str = pydantic.Field()
    """
    Client first name
    """

    last_name: str = pydantic.Field()
    """
    Client last name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
