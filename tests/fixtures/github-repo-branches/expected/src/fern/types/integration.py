

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .integration_permissions import IntegrationPermissions
from .nullable_simple_user import NullableSimpleUser


class Integration(UniversalBaseModel):
    """
    GitHub apps are a new way to extend GitHub. They can be installed directly on organizations and user accounts and granted access to specific repositories. They come with granular permissions and built-in webhooks. GitHub apps are first class actors within GitHub.
    """

    id: int = pydantic.Field()
    """
    Unique identifier of the GitHub app
    """

    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    The slug name of the GitHub app
    """

    node_id: str
    owner: NullableSimpleUser
    name: str = pydantic.Field()
    """
    The name of the GitHub app
    """

    description: str
    external_url: str
    html_url: str
    created_at: dt.datetime
    updated_at: dt.datetime
    permissions: IntegrationPermissions = pydantic.Field()
    """
    The set of permissions for the GitHub app
    """

    events: typing.List[str] = pydantic.Field()
    """
    The list of events for the GitHub app
    """

    installations_count: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of installations associated with the GitHub app
    """

    client_id: typing.Optional[str] = None
    client_secret: typing.Optional[str] = None
    webhook_secret: typing.Optional[str] = None
    pem: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
