

import typing

from .aws_regions import AwsRegions
from .azure_regions import AzureRegions

Regions = typing.Union[AzureRegions, AwsRegions]
