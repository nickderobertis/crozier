

import typing

GeneralNameType = typing.Union[
    typing.Literal["dns", "email", "ip", "uri", "otherName", "directoryName", "registeredId"], typing.Any
]
