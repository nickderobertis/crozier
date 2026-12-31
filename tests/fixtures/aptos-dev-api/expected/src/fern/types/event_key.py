

EventKey = str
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
