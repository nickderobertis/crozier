

import typing

JsonNode = typing.Dict[str, typing.Any]
"""
Resource list members. Each member is raw JSON. The content depends on the resource list type. For example, if the resource list type is TAG, then the member  is a JSON array of TAG key/name pairs.
"""
