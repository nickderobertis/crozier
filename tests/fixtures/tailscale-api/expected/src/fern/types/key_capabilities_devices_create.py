

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KeyCapabilitiesDevicesCreate(UniversalBaseModel):
    """
    `create` specifies the key's permissions when creating devices.
    """

    reusable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    reusable for auth keys only; reusable auth keys can be used multiple times to register different devices.
    Learn more about reusable auth keys at https://tailscale.com/kb/1085/#types-of-auth-keys.
    """

    ephemeral: typing.Optional[bool] = pydantic.Field(default=None)
    """
    ephemeral for auth keys only; ephemeral keys are used to connect and then clean up short-lived devices.
    Learn about ephemeral nodes at https://tailscale.com/kb/1111/.
    """

    preauthorized: typing.Optional[bool] = pydantic.Field(default=None)
    """
    preauthorized for auth keys only; these are also referred to as "pre-approved" keys. 'true' means that devices
    registered with this key won't require additional approval from a tailnet admin.
    Learn about device approval at https://tailscale.com/kb/1099/.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    tags are the tags that will be set on devices registered with this key.
    Learn about tags at https://tailscale.com/kb/1068/.
    
    Whether tags are required or optional depends on the owner of the auth key:
    - When creating an auth key owned by the tailnet (using OAuth), it must have tags. The auth tags specified for that new auth key must exactly match the tags that are on the OAuth client used to create that auth key (or they must be tags that are owned by the tags that are on the OAuth client used to create the auth key).
    - When creating an auth key owned by a user (using a user's access token), tags are optional.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
