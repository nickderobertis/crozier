

import typing

from .individual_owner import IndividualOwner

IndividualOwnerList = typing.List[IndividualOwner]
"""
List of owners in the account. There should be only one primary account owner which is mentioned in their role_type.
"""
