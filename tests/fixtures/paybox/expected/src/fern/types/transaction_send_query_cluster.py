

import typing

from .bitcoin_cluster import BitcoinCluster
from .cluster import Cluster
from .eth_cluster import EthCluster
from .usdc_cluster import UsdcCluster

TransactionSendQueryCluster = typing.Union[EthCluster, Cluster, BitcoinCluster, UsdcCluster]
