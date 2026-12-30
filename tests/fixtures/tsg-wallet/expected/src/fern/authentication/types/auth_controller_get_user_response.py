

import typing

from ...types.authenticated_user import AuthenticatedUser
from ...types.unauthenticated_user import UnauthenticatedUser

AuthControllerGetUserResponse = typing.Union[AuthenticatedUser, UnauthenticatedUser]
