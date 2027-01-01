

import typing

from .aws_provider_settings import AwsProviderSettings
from .azure_provider_settings import AzureProviderSettings

CloudProviderSettings = typing.Union[AzureProviderSettings, AwsProviderSettings]
