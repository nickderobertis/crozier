

import typing

SecretType = typing.Union[
    typing.Literal["basicAuth", "apiKey", "jwtToken", "privateKey", "secretKey", "keyStore", "keyValue", "generic"],
    typing.Any,
]
