

import typing

LocationId = typing.Optional[int]
"""
Optional external location identifier; send an integer JSON literal. No registry lookup is performed. Missing and null are equivalent and omitted in responses. Zero is valid.
"""
