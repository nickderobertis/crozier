

import typing

ErrorErrno = typing.Union[
    typing.Literal["EINVAL", "EACCES", "ENOENT", "EBUSY", "EOPNOTSUPP", "ETIMEDOUT", "EIO"], typing.Any
]
