

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .validate_and_test_policy_file_request_body_zero_item_src_posture_attrs_value import (
    ValidateAndTestPolicyFileRequestBodyZeroItemSrcPostureAttrsValue,
)


class ValidateAndTestPolicyFileRequestBodyZeroItem(UniversalBaseModel):
    src: str = pydantic.Field()
    """
    Specifies the user identity to test, which can be 
    a [user's email address](https://tailscale.com/kb/1337/acl-syntax#reference-users),
    a [group](https://tailscale.com/kb/1337/acl-syntax#groups),
    a [tag](https://tailscale.com/kb/1068/acl-tags),
    or a [host](https://tailscale.com/kb/1337/acl-syntax#hosts) that maps to an IP address.
    The test case runs from the perspective of a device authenticated with the provided identity.
    """

    src_posture_attrs: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, ValidateAndTestPolicyFileRequestBodyZeroItemSrcPostureAttrsValue]],
        FieldMetadata(alias="srcPostureAttrs"),
        pydantic.Field(
            alias="srcPostureAttrs",
            description="Specifies the [device posture attributes](https://tailscale.com/kb/1337/acl-syntax#proto-1)\nas key-value pairs to use when evaluating posture conditions in access rules.\nYou only need to use this field if the access rules contain \n[device posture conditions](https://tailscale.com/kb/1288/device-posture#device-posture-conditions).",
        ),
    ] = None
    """
    Specifies the [device posture attributes](https://tailscale.com/kb/1337/acl-syntax#proto-1)
    as key-value pairs to use when evaluating posture conditions in access rules.
    You only need to use this field if the access rules contain 
    [device posture conditions](https://tailscale.com/kb/1288/device-posture#device-posture-conditions).
    """

    proto: typing.Optional[str] = pydantic.Field(default=None)
    """
    Specifies the IP protocol for `accept` and `deny` rules,
    similar to the `proto` field in [ACL rules](https://tailscale.com/kb/1337/acl-syntax#acls).
    When omitted, the test checks for either TCP or UDP access.
    """

    accept: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Specifies destinations to accept. Each destination in the list is of the form `host:port`
    where `port` is a single numeric port and `host` is in the format described in the
    [acl syntax](https://tailscale.com/kb/1337/acl-syntax#accept-and-deny-destinations) documentation.
    
    Sources in `src` and `destinations` must refer to specific entities and do not support `*` wildcards.
    For example, an `accept` destination cannot be `tags:*`.
    """

    deny: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Specifies destinations to deny. Each destination in the list is of the form `host:port`
    where `port` is a single numeric port and `host` is in the format described in the
    [acl syntax](https://tailscale.com/kb/1337/acl-syntax#accept-and-deny-destinations) documentation.
    
    Sources in `src` and `destinations` must refer to specific entities and do not support `*` wildcards.
    For example, a `deny` destination cannot be `tags:*`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
