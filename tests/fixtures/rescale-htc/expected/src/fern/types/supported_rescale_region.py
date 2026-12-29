

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SupportedRescaleRegion(enum.StrEnum):
    AWS_AP_SOUTHEAST1 = "AWS_AP_SOUTHEAST_1"
    AWS_CA_CENTRAL1 = "AWS_CA_CENTRAL_1"
    AWS_EU_NORTH1 = "AWS_EU_NORTH_1"
    AWS_EU_CENTRAL1 = "AWS_EU_CENTRAL_1"
    AWS_EU_WEST1 = "AWS_EU_WEST_1"
    AWS_EU_WEST2 = "AWS_EU_WEST_2"
    AWS_EU_WEST3 = "AWS_EU_WEST_3"
    AWS_SA_EAST1 = "AWS_SA_EAST_1"
    AWS_US_EAST2 = "AWS_US_EAST_2"
    AWS_US_WEST2 = "AWS_US_WEST_2"
    AWS_US_EAST1 = "AWS_US_EAST_1"
    GCP_ASIA_SOUTHEAST1 = "GCP_ASIA_SOUTHEAST_1"
    GCP_US_CENTRAL1 = "GCP_US_CENTRAL_1"
    GCP_US_EAST1 = "GCP_US_EAST_1"
    GCP_US_EAST2 = "GCP_US_EAST_2"
    GCP_US_EAST4 = "GCP_US_EAST_4"
    GCP_US_WEST1 = "GCP_US_WEST_1"
    GCP_US_WEST4 = "GCP_US_WEST_4"
    GCP_EU_WEST1 = "GCP_EU_WEST_1"
    GCP_EU_WEST2 = "GCP_EU_WEST_2"
    GCP_EU_WEST3 = "GCP_EU_WEST_3"
    GCP_EU_WEST4 = "GCP_EU_WEST_4"
    GCP_CA_CENTRAL1 = "GCP_CA_CENTRAL_1"
    AZURE_US_WEST2 = "AZURE_US_WEST_2"
    AZURE_US_SOUTHCENTRAL = "AZURE_US_SOUTHCENTRAL"

    def visit(
        self,
        aws_ap_southeast1: typing.Callable[[], T_Result],
        aws_ca_central1: typing.Callable[[], T_Result],
        aws_eu_north1: typing.Callable[[], T_Result],
        aws_eu_central1: typing.Callable[[], T_Result],
        aws_eu_west1: typing.Callable[[], T_Result],
        aws_eu_west2: typing.Callable[[], T_Result],
        aws_eu_west3: typing.Callable[[], T_Result],
        aws_sa_east1: typing.Callable[[], T_Result],
        aws_us_east2: typing.Callable[[], T_Result],
        aws_us_west2: typing.Callable[[], T_Result],
        aws_us_east1: typing.Callable[[], T_Result],
        gcp_asia_southeast1: typing.Callable[[], T_Result],
        gcp_us_central1: typing.Callable[[], T_Result],
        gcp_us_east1: typing.Callable[[], T_Result],
        gcp_us_east2: typing.Callable[[], T_Result],
        gcp_us_east4: typing.Callable[[], T_Result],
        gcp_us_west1: typing.Callable[[], T_Result],
        gcp_us_west4: typing.Callable[[], T_Result],
        gcp_eu_west1: typing.Callable[[], T_Result],
        gcp_eu_west2: typing.Callable[[], T_Result],
        gcp_eu_west3: typing.Callable[[], T_Result],
        gcp_eu_west4: typing.Callable[[], T_Result],
        gcp_ca_central1: typing.Callable[[], T_Result],
        azure_us_west2: typing.Callable[[], T_Result],
        azure_us_southcentral: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SupportedRescaleRegion.AWS_AP_SOUTHEAST1:
            return aws_ap_southeast1()
        if self is SupportedRescaleRegion.AWS_CA_CENTRAL1:
            return aws_ca_central1()
        if self is SupportedRescaleRegion.AWS_EU_NORTH1:
            return aws_eu_north1()
        if self is SupportedRescaleRegion.AWS_EU_CENTRAL1:
            return aws_eu_central1()
        if self is SupportedRescaleRegion.AWS_EU_WEST1:
            return aws_eu_west1()
        if self is SupportedRescaleRegion.AWS_EU_WEST2:
            return aws_eu_west2()
        if self is SupportedRescaleRegion.AWS_EU_WEST3:
            return aws_eu_west3()
        if self is SupportedRescaleRegion.AWS_SA_EAST1:
            return aws_sa_east1()
        if self is SupportedRescaleRegion.AWS_US_EAST2:
            return aws_us_east2()
        if self is SupportedRescaleRegion.AWS_US_WEST2:
            return aws_us_west2()
        if self is SupportedRescaleRegion.AWS_US_EAST1:
            return aws_us_east1()
        if self is SupportedRescaleRegion.GCP_ASIA_SOUTHEAST1:
            return gcp_asia_southeast1()
        if self is SupportedRescaleRegion.GCP_US_CENTRAL1:
            return gcp_us_central1()
        if self is SupportedRescaleRegion.GCP_US_EAST1:
            return gcp_us_east1()
        if self is SupportedRescaleRegion.GCP_US_EAST2:
            return gcp_us_east2()
        if self is SupportedRescaleRegion.GCP_US_EAST4:
            return gcp_us_east4()
        if self is SupportedRescaleRegion.GCP_US_WEST1:
            return gcp_us_west1()
        if self is SupportedRescaleRegion.GCP_US_WEST4:
            return gcp_us_west4()
        if self is SupportedRescaleRegion.GCP_EU_WEST1:
            return gcp_eu_west1()
        if self is SupportedRescaleRegion.GCP_EU_WEST2:
            return gcp_eu_west2()
        if self is SupportedRescaleRegion.GCP_EU_WEST3:
            return gcp_eu_west3()
        if self is SupportedRescaleRegion.GCP_EU_WEST4:
            return gcp_eu_west4()
        if self is SupportedRescaleRegion.GCP_CA_CENTRAL1:
            return gcp_ca_central1()
        if self is SupportedRescaleRegion.AZURE_US_WEST2:
            return azure_us_west2()
        if self is SupportedRescaleRegion.AZURE_US_SOUTHCENTRAL:
            return azure_us_southcentral()
