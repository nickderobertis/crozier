



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .analytics_browsers import AnalyticsBrowsers
    from .analytics_cities import AnalyticsCities
    from .analytics_cities_country import AnalyticsCitiesCountry
    from .analytics_continents import AnalyticsContinents
    from .analytics_continents_continent import AnalyticsContinentsContinent
    from .analytics_count import AnalyticsCount
    from .analytics_countries import AnalyticsCountries
    from .analytics_countries_city import AnalyticsCountriesCity
    from .analytics_countries_country import AnalyticsCountriesCountry
    from .analytics_devices import AnalyticsDevices
    from .analytics_os import AnalyticsOs
    from .analytics_referer_urls import AnalyticsRefererUrls
    from .analytics_referers import AnalyticsReferers
    from .analytics_timeseries import AnalyticsTimeseries
    from .analytics_top_links import AnalyticsTopLinks
    from .analytics_top_urls import AnalyticsTopUrls
    from .analytics_triggers import AnalyticsTriggers
    from .analytics_triggers_trigger import AnalyticsTriggersTrigger
    from .bad_request_error_body import BadRequestErrorBody
    from .bad_request_error_body_error import BadRequestErrorBodyError
    from .bad_request_error_body_error_code import BadRequestErrorBodyErrorCode
    from .click_event import ClickEvent
    from .click_event_click import ClickEventClick
    from .click_event_event import ClickEventEvent
    from .click_event_link import ClickEventLink
    from .click_event_link_geo import ClickEventLinkGeo
    from .conflict_error_body import ConflictErrorBody
    from .conflict_error_body_error import ConflictErrorBodyError
    from .conflict_error_body_error_code import ConflictErrorBodyErrorCode
    from .continent_code import ContinentCode
    from .country_code import CountryCode
    from .domain_schema import DomainSchema
    from .domain_schema_registered_domain import DomainSchemaRegisteredDomain
    from .forbidden_error_body import ForbiddenErrorBody
    from .forbidden_error_body_error import ForbiddenErrorBodyError
    from .forbidden_error_body_error_code import ForbiddenErrorBodyErrorCode
    from .get_links_count_request_group_by import GetLinksCountRequestGroupBy
    from .get_links_count_request_group_by_one import GetLinksCountRequestGroupByOne
    from .get_links_count_request_group_by_two import GetLinksCountRequestGroupByTwo
    from .get_links_count_request_group_by_zero import GetLinksCountRequestGroupByZero
    from .gone_error_body import GoneErrorBody
    from .gone_error_body_error import GoneErrorBodyError
    from .gone_error_body_error_code import GoneErrorBodyErrorCode
    from .internal_server_error_body import InternalServerErrorBody
    from .internal_server_error_body_error import InternalServerErrorBodyError
    from .internal_server_error_body_error_code import InternalServerErrorBodyErrorCode
    from .lead_created_event import LeadCreatedEvent
    from .lead_created_event_data import LeadCreatedEventData
    from .lead_created_event_data_click import LeadCreatedEventDataClick
    from .lead_created_event_data_customer import LeadCreatedEventDataCustomer
    from .lead_created_event_data_customer_discount import LeadCreatedEventDataCustomerDiscount
    from .lead_created_event_data_customer_discount_interval import LeadCreatedEventDataCustomerDiscountInterval
    from .lead_created_event_data_customer_discount_type import LeadCreatedEventDataCustomerDiscountType
    from .lead_created_event_data_customer_link import LeadCreatedEventDataCustomerLink
    from .lead_created_event_data_customer_partner import LeadCreatedEventDataCustomerPartner
    from .lead_created_event_data_link import LeadCreatedEventDataLink
    from .lead_created_event_data_link_geo import LeadCreatedEventDataLinkGeo
    from .lead_created_event_event import LeadCreatedEventEvent
    from .lead_event import LeadEvent
    from .lead_event_click import LeadEventClick
    from .lead_event_customer import LeadEventCustomer
    from .lead_event_customer_discount import LeadEventCustomerDiscount
    from .lead_event_customer_discount_interval import LeadEventCustomerDiscountInterval
    from .lead_event_customer_discount_type import LeadEventCustomerDiscountType
    from .lead_event_customer_link import LeadEventCustomerLink
    from .lead_event_customer_partner import LeadEventCustomerPartner
    from .lead_event_event import LeadEventEvent
    from .lead_event_link import LeadEventLink
    from .lead_event_link_geo import LeadEventLinkGeo
    from .link_clicked_event import LinkClickedEvent
    from .link_clicked_event_data import LinkClickedEventData
    from .link_clicked_event_data_click import LinkClickedEventDataClick
    from .link_clicked_event_data_link import LinkClickedEventDataLink
    from .link_clicked_event_data_link_geo import LinkClickedEventDataLinkGeo
    from .link_clicked_event_event import LinkClickedEventEvent
    from .link_geo_targeting import LinkGeoTargeting
    from .link_schema import LinkSchema
    from .link_schema_geo import LinkSchemaGeo
    from .link_webhook_event import LinkWebhookEvent
    from .link_webhook_event_data import LinkWebhookEventData
    from .link_webhook_event_data_geo import LinkWebhookEventDataGeo
    from .link_webhook_event_event import LinkWebhookEventEvent
    from .link_webhook_event_event_one import LinkWebhookEventEventOne
    from .link_webhook_event_event_two import LinkWebhookEventEventTwo
    from .link_webhook_event_event_zero import LinkWebhookEventEventZero
    from .not_found_error_body import NotFoundErrorBody
    from .not_found_error_body_error import NotFoundErrorBodyError
    from .not_found_error_body_error_code import NotFoundErrorBodyErrorCode
    from .region_code import RegionCode
    from .sale_created_event import SaleCreatedEvent
    from .sale_created_event_data import SaleCreatedEventData
    from .sale_created_event_data_click import SaleCreatedEventDataClick
    from .sale_created_event_data_customer import SaleCreatedEventDataCustomer
    from .sale_created_event_data_customer_discount import SaleCreatedEventDataCustomerDiscount
    from .sale_created_event_data_customer_discount_interval import SaleCreatedEventDataCustomerDiscountInterval
    from .sale_created_event_data_customer_discount_type import SaleCreatedEventDataCustomerDiscountType
    from .sale_created_event_data_customer_link import SaleCreatedEventDataCustomerLink
    from .sale_created_event_data_customer_partner import SaleCreatedEventDataCustomerPartner
    from .sale_created_event_data_link import SaleCreatedEventDataLink
    from .sale_created_event_data_link_geo import SaleCreatedEventDataLinkGeo
    from .sale_created_event_data_sale import SaleCreatedEventDataSale
    from .sale_created_event_event import SaleCreatedEventEvent
    from .sale_event import SaleEvent
    from .sale_event_click import SaleEventClick
    from .sale_event_customer import SaleEventCustomer
    from .sale_event_customer_discount import SaleEventCustomerDiscount
    from .sale_event_customer_discount_interval import SaleEventCustomerDiscountInterval
    from .sale_event_customer_discount_type import SaleEventCustomerDiscountType
    from .sale_event_customer_link import SaleEventCustomerLink
    from .sale_event_customer_partner import SaleEventCustomerPartner
    from .sale_event_event import SaleEventEvent
    from .sale_event_link import SaleEventLink
    from .sale_event_link_geo import SaleEventLinkGeo
    from .sale_event_sale import SaleEventSale
    from .sale_event_sale_payment_processor import SaleEventSalePaymentProcessor
    from .tag_schema import TagSchema
    from .tag_schema_color import TagSchemaColor
    from .too_many_requests_error_body import TooManyRequestsErrorBody
    from .too_many_requests_error_body_error import TooManyRequestsErrorBodyError
    from .too_many_requests_error_body_error_code import TooManyRequestsErrorBodyErrorCode
    from .unauthorized_error_body import UnauthorizedErrorBody
    from .unauthorized_error_body_error import UnauthorizedErrorBodyError
    from .unauthorized_error_body_error_code import UnauthorizedErrorBodyErrorCode
    from .unprocessable_entity_error_body import UnprocessableEntityErrorBody
    from .unprocessable_entity_error_body_error import UnprocessableEntityErrorBodyError
    from .unprocessable_entity_error_body_error_code import UnprocessableEntityErrorBodyErrorCode
    from .webhook_event import WebhookEvent
    from .workspace_schema import WorkspaceSchema
    from .workspace_schema_domains_item import WorkspaceSchemaDomainsItem
    from .workspace_schema_plan import WorkspaceSchemaPlan
    from .workspace_schema_users_item import WorkspaceSchemaUsersItem
    from .workspace_schema_users_item_role import WorkspaceSchemaUsersItemRole
_dynamic_imports: typing.Dict[str, str] = {
    "AnalyticsBrowsers": ".analytics_browsers",
    "AnalyticsCities": ".analytics_cities",
    "AnalyticsCitiesCountry": ".analytics_cities_country",
    "AnalyticsContinents": ".analytics_continents",
    "AnalyticsContinentsContinent": ".analytics_continents_continent",
    "AnalyticsCount": ".analytics_count",
    "AnalyticsCountries": ".analytics_countries",
    "AnalyticsCountriesCity": ".analytics_countries_city",
    "AnalyticsCountriesCountry": ".analytics_countries_country",
    "AnalyticsDevices": ".analytics_devices",
    "AnalyticsOs": ".analytics_os",
    "AnalyticsRefererUrls": ".analytics_referer_urls",
    "AnalyticsReferers": ".analytics_referers",
    "AnalyticsTimeseries": ".analytics_timeseries",
    "AnalyticsTopLinks": ".analytics_top_links",
    "AnalyticsTopUrls": ".analytics_top_urls",
    "AnalyticsTriggers": ".analytics_triggers",
    "AnalyticsTriggersTrigger": ".analytics_triggers_trigger",
    "BadRequestErrorBody": ".bad_request_error_body",
    "BadRequestErrorBodyError": ".bad_request_error_body_error",
    "BadRequestErrorBodyErrorCode": ".bad_request_error_body_error_code",
    "ClickEvent": ".click_event",
    "ClickEventClick": ".click_event_click",
    "ClickEventEvent": ".click_event_event",
    "ClickEventLink": ".click_event_link",
    "ClickEventLinkGeo": ".click_event_link_geo",
    "ConflictErrorBody": ".conflict_error_body",
    "ConflictErrorBodyError": ".conflict_error_body_error",
    "ConflictErrorBodyErrorCode": ".conflict_error_body_error_code",
    "ContinentCode": ".continent_code",
    "CountryCode": ".country_code",
    "DomainSchema": ".domain_schema",
    "DomainSchemaRegisteredDomain": ".domain_schema_registered_domain",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "ForbiddenErrorBodyError": ".forbidden_error_body_error",
    "ForbiddenErrorBodyErrorCode": ".forbidden_error_body_error_code",
    "GetLinksCountRequestGroupBy": ".get_links_count_request_group_by",
    "GetLinksCountRequestGroupByOne": ".get_links_count_request_group_by_one",
    "GetLinksCountRequestGroupByTwo": ".get_links_count_request_group_by_two",
    "GetLinksCountRequestGroupByZero": ".get_links_count_request_group_by_zero",
    "GoneErrorBody": ".gone_error_body",
    "GoneErrorBodyError": ".gone_error_body_error",
    "GoneErrorBodyErrorCode": ".gone_error_body_error_code",
    "InternalServerErrorBody": ".internal_server_error_body",
    "InternalServerErrorBodyError": ".internal_server_error_body_error",
    "InternalServerErrorBodyErrorCode": ".internal_server_error_body_error_code",
    "LeadCreatedEvent": ".lead_created_event",
    "LeadCreatedEventData": ".lead_created_event_data",
    "LeadCreatedEventDataClick": ".lead_created_event_data_click",
    "LeadCreatedEventDataCustomer": ".lead_created_event_data_customer",
    "LeadCreatedEventDataCustomerDiscount": ".lead_created_event_data_customer_discount",
    "LeadCreatedEventDataCustomerDiscountInterval": ".lead_created_event_data_customer_discount_interval",
    "LeadCreatedEventDataCustomerDiscountType": ".lead_created_event_data_customer_discount_type",
    "LeadCreatedEventDataCustomerLink": ".lead_created_event_data_customer_link",
    "LeadCreatedEventDataCustomerPartner": ".lead_created_event_data_customer_partner",
    "LeadCreatedEventDataLink": ".lead_created_event_data_link",
    "LeadCreatedEventDataLinkGeo": ".lead_created_event_data_link_geo",
    "LeadCreatedEventEvent": ".lead_created_event_event",
    "LeadEvent": ".lead_event",
    "LeadEventClick": ".lead_event_click",
    "LeadEventCustomer": ".lead_event_customer",
    "LeadEventCustomerDiscount": ".lead_event_customer_discount",
    "LeadEventCustomerDiscountInterval": ".lead_event_customer_discount_interval",
    "LeadEventCustomerDiscountType": ".lead_event_customer_discount_type",
    "LeadEventCustomerLink": ".lead_event_customer_link",
    "LeadEventCustomerPartner": ".lead_event_customer_partner",
    "LeadEventEvent": ".lead_event_event",
    "LeadEventLink": ".lead_event_link",
    "LeadEventLinkGeo": ".lead_event_link_geo",
    "LinkClickedEvent": ".link_clicked_event",
    "LinkClickedEventData": ".link_clicked_event_data",
    "LinkClickedEventDataClick": ".link_clicked_event_data_click",
    "LinkClickedEventDataLink": ".link_clicked_event_data_link",
    "LinkClickedEventDataLinkGeo": ".link_clicked_event_data_link_geo",
    "LinkClickedEventEvent": ".link_clicked_event_event",
    "LinkGeoTargeting": ".link_geo_targeting",
    "LinkSchema": ".link_schema",
    "LinkSchemaGeo": ".link_schema_geo",
    "LinkWebhookEvent": ".link_webhook_event",
    "LinkWebhookEventData": ".link_webhook_event_data",
    "LinkWebhookEventDataGeo": ".link_webhook_event_data_geo",
    "LinkWebhookEventEvent": ".link_webhook_event_event",
    "LinkWebhookEventEventOne": ".link_webhook_event_event_one",
    "LinkWebhookEventEventTwo": ".link_webhook_event_event_two",
    "LinkWebhookEventEventZero": ".link_webhook_event_event_zero",
    "NotFoundErrorBody": ".not_found_error_body",
    "NotFoundErrorBodyError": ".not_found_error_body_error",
    "NotFoundErrorBodyErrorCode": ".not_found_error_body_error_code",
    "RegionCode": ".region_code",
    "SaleCreatedEvent": ".sale_created_event",
    "SaleCreatedEventData": ".sale_created_event_data",
    "SaleCreatedEventDataClick": ".sale_created_event_data_click",
    "SaleCreatedEventDataCustomer": ".sale_created_event_data_customer",
    "SaleCreatedEventDataCustomerDiscount": ".sale_created_event_data_customer_discount",
    "SaleCreatedEventDataCustomerDiscountInterval": ".sale_created_event_data_customer_discount_interval",
    "SaleCreatedEventDataCustomerDiscountType": ".sale_created_event_data_customer_discount_type",
    "SaleCreatedEventDataCustomerLink": ".sale_created_event_data_customer_link",
    "SaleCreatedEventDataCustomerPartner": ".sale_created_event_data_customer_partner",
    "SaleCreatedEventDataLink": ".sale_created_event_data_link",
    "SaleCreatedEventDataLinkGeo": ".sale_created_event_data_link_geo",
    "SaleCreatedEventDataSale": ".sale_created_event_data_sale",
    "SaleCreatedEventEvent": ".sale_created_event_event",
    "SaleEvent": ".sale_event",
    "SaleEventClick": ".sale_event_click",
    "SaleEventCustomer": ".sale_event_customer",
    "SaleEventCustomerDiscount": ".sale_event_customer_discount",
    "SaleEventCustomerDiscountInterval": ".sale_event_customer_discount_interval",
    "SaleEventCustomerDiscountType": ".sale_event_customer_discount_type",
    "SaleEventCustomerLink": ".sale_event_customer_link",
    "SaleEventCustomerPartner": ".sale_event_customer_partner",
    "SaleEventEvent": ".sale_event_event",
    "SaleEventLink": ".sale_event_link",
    "SaleEventLinkGeo": ".sale_event_link_geo",
    "SaleEventSale": ".sale_event_sale",
    "SaleEventSalePaymentProcessor": ".sale_event_sale_payment_processor",
    "TagSchema": ".tag_schema",
    "TagSchemaColor": ".tag_schema_color",
    "TooManyRequestsErrorBody": ".too_many_requests_error_body",
    "TooManyRequestsErrorBodyError": ".too_many_requests_error_body_error",
    "TooManyRequestsErrorBodyErrorCode": ".too_many_requests_error_body_error_code",
    "UnauthorizedErrorBody": ".unauthorized_error_body",
    "UnauthorizedErrorBodyError": ".unauthorized_error_body_error",
    "UnauthorizedErrorBodyErrorCode": ".unauthorized_error_body_error_code",
    "UnprocessableEntityErrorBody": ".unprocessable_entity_error_body",
    "UnprocessableEntityErrorBodyError": ".unprocessable_entity_error_body_error",
    "UnprocessableEntityErrorBodyErrorCode": ".unprocessable_entity_error_body_error_code",
    "WebhookEvent": ".webhook_event",
    "WorkspaceSchema": ".workspace_schema",
    "WorkspaceSchemaDomainsItem": ".workspace_schema_domains_item",
    "WorkspaceSchemaPlan": ".workspace_schema_plan",
    "WorkspaceSchemaUsersItem": ".workspace_schema_users_item",
    "WorkspaceSchemaUsersItemRole": ".workspace_schema_users_item_role",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AnalyticsBrowsers",
    "AnalyticsCities",
    "AnalyticsCitiesCountry",
    "AnalyticsContinents",
    "AnalyticsContinentsContinent",
    "AnalyticsCount",
    "AnalyticsCountries",
    "AnalyticsCountriesCity",
    "AnalyticsCountriesCountry",
    "AnalyticsDevices",
    "AnalyticsOs",
    "AnalyticsRefererUrls",
    "AnalyticsReferers",
    "AnalyticsTimeseries",
    "AnalyticsTopLinks",
    "AnalyticsTopUrls",
    "AnalyticsTriggers",
    "AnalyticsTriggersTrigger",
    "BadRequestErrorBody",
    "BadRequestErrorBodyError",
    "BadRequestErrorBodyErrorCode",
    "ClickEvent",
    "ClickEventClick",
    "ClickEventEvent",
    "ClickEventLink",
    "ClickEventLinkGeo",
    "ConflictErrorBody",
    "ConflictErrorBodyError",
    "ConflictErrorBodyErrorCode",
    "ContinentCode",
    "CountryCode",
    "DomainSchema",
    "DomainSchemaRegisteredDomain",
    "ForbiddenErrorBody",
    "ForbiddenErrorBodyError",
    "ForbiddenErrorBodyErrorCode",
    "GetLinksCountRequestGroupBy",
    "GetLinksCountRequestGroupByOne",
    "GetLinksCountRequestGroupByTwo",
    "GetLinksCountRequestGroupByZero",
    "GoneErrorBody",
    "GoneErrorBodyError",
    "GoneErrorBodyErrorCode",
    "InternalServerErrorBody",
    "InternalServerErrorBodyError",
    "InternalServerErrorBodyErrorCode",
    "LeadCreatedEvent",
    "LeadCreatedEventData",
    "LeadCreatedEventDataClick",
    "LeadCreatedEventDataCustomer",
    "LeadCreatedEventDataCustomerDiscount",
    "LeadCreatedEventDataCustomerDiscountInterval",
    "LeadCreatedEventDataCustomerDiscountType",
    "LeadCreatedEventDataCustomerLink",
    "LeadCreatedEventDataCustomerPartner",
    "LeadCreatedEventDataLink",
    "LeadCreatedEventDataLinkGeo",
    "LeadCreatedEventEvent",
    "LeadEvent",
    "LeadEventClick",
    "LeadEventCustomer",
    "LeadEventCustomerDiscount",
    "LeadEventCustomerDiscountInterval",
    "LeadEventCustomerDiscountType",
    "LeadEventCustomerLink",
    "LeadEventCustomerPartner",
    "LeadEventEvent",
    "LeadEventLink",
    "LeadEventLinkGeo",
    "LinkClickedEvent",
    "LinkClickedEventData",
    "LinkClickedEventDataClick",
    "LinkClickedEventDataLink",
    "LinkClickedEventDataLinkGeo",
    "LinkClickedEventEvent",
    "LinkGeoTargeting",
    "LinkSchema",
    "LinkSchemaGeo",
    "LinkWebhookEvent",
    "LinkWebhookEventData",
    "LinkWebhookEventDataGeo",
    "LinkWebhookEventEvent",
    "LinkWebhookEventEventOne",
    "LinkWebhookEventEventTwo",
    "LinkWebhookEventEventZero",
    "NotFoundErrorBody",
    "NotFoundErrorBodyError",
    "NotFoundErrorBodyErrorCode",
    "RegionCode",
    "SaleCreatedEvent",
    "SaleCreatedEventData",
    "SaleCreatedEventDataClick",
    "SaleCreatedEventDataCustomer",
    "SaleCreatedEventDataCustomerDiscount",
    "SaleCreatedEventDataCustomerDiscountInterval",
    "SaleCreatedEventDataCustomerDiscountType",
    "SaleCreatedEventDataCustomerLink",
    "SaleCreatedEventDataCustomerPartner",
    "SaleCreatedEventDataLink",
    "SaleCreatedEventDataLinkGeo",
    "SaleCreatedEventDataSale",
    "SaleCreatedEventEvent",
    "SaleEvent",
    "SaleEventClick",
    "SaleEventCustomer",
    "SaleEventCustomerDiscount",
    "SaleEventCustomerDiscountInterval",
    "SaleEventCustomerDiscountType",
    "SaleEventCustomerLink",
    "SaleEventCustomerPartner",
    "SaleEventEvent",
    "SaleEventLink",
    "SaleEventLinkGeo",
    "SaleEventSale",
    "SaleEventSalePaymentProcessor",
    "TagSchema",
    "TagSchemaColor",
    "TooManyRequestsErrorBody",
    "TooManyRequestsErrorBodyError",
    "TooManyRequestsErrorBodyErrorCode",
    "UnauthorizedErrorBody",
    "UnauthorizedErrorBodyError",
    "UnauthorizedErrorBodyErrorCode",
    "UnprocessableEntityErrorBody",
    "UnprocessableEntityErrorBodyError",
    "UnprocessableEntityErrorBodyErrorCode",
    "WebhookEvent",
    "WorkspaceSchema",
    "WorkspaceSchemaDomainsItem",
    "WorkspaceSchemaPlan",
    "WorkspaceSchemaUsersItem",
    "WorkspaceSchemaUsersItemRole",
]
