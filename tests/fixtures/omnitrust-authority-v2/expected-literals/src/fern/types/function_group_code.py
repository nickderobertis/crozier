

import typing

FunctionGroupCode = typing.Union[
    typing.Literal[
        "credentialProvider",
        "legacyAuthorityProvider",
        "authorityProvider",
        "discoveryProvider",
        "entityProvider",
        "complianceProvider",
        "complianceProviderV2",
        "cryptographyProvider",
        "notificationProvider",
    ],
    typing.Any,
]
