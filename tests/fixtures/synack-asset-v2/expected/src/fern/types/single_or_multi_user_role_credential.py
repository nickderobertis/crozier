

import typing

from .user_role_credential import UserRoleCredential

SingleOrMultiUserRoleCredential = typing.Union[UserRoleCredential, typing.List[UserRoleCredential]]
