

import typing

from .blank_enum import BlankEnum
from .null_enum import NullEnum
from .sign_up_type_enum import SignUpTypeEnum

PatchedSamlCurrentUserSignUpType = typing.Union[SignUpTypeEnum, BlankEnum, typing.Optional[NullEnum]]
