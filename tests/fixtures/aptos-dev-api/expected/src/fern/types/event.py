

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Event(UniversalBaseModel):
    """
    Event `key` and `sequence_number` are global identifier of the event.

    Event `sequence_number` starts from 0 for each event key.

    Event `type` is the type information of the event `data`, you can use the `type`
    to decode the `data` JSON.
    """

    key: str = pydantic.Field()
    """
    Event key is a global index for an event stream.
    
    It is hex-encoded BCS bytes of `EventHandle` `guid` field value, which is
    a combination of a `uint64` creation number and account address
    (without trimming leading zeros).
    
    For example, event key `0x00000000000000000000000000000000000000000a550c18`
    is combined by the following 2 parts:
      1. `0000000000000000`: `uint64` representation of `0`.
      2. `0000000000000000000000000a550c18`: 16 bytes of account address.
    """

    sequence_number: str = pydantic.Field()
    """
    Event `sequence_number` is unique id of an event in an event stream.
    Event `sequence_number` starts from 0 for each event key.
    """

    type: str = pydantic.Field()
    """
    String representation of an on-chain Move type tag that is exposed in transaction payload.
    
    Values:
      - bool
      - u8
      - u64
      - u128
      - address
      - signer
      - vector: `vector<{non-reference MoveTypeId}>`
      - struct: `{address}::{module_name}::{struct_name}::<{generic types}>`
    
    Vector type value examples:
      * `vector<u8>`
      * `vector<vector<u64>>`
      * `vector<0x1::AptosAccount::Balance<0x1::XDX::XDX>>`
    
    Struct type value examples:
      * `0x1::Aptos::Aptos<0x1::XDX::XDX>`
      * `0x1::Abc::Abc<vector<u8>, vector<u64>>`
      * `0x1::AptosAccount::AccountOperationsCapability`
    
    Note:
      1. Empty chars should be ignored when comparing 2 struct tag ids.
      2. When used in an URL path, should be encoded by url-encoding (AKA percent-encoding).
    """

    data: typing.Any

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
