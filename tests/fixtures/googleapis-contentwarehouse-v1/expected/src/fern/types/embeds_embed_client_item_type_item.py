

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmbedsEmbedClientItemTypeItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    ACTION_V2 = "ACTION_V2"
    ADD_ACTION_V2 = "ADD_ACTION_V2"
    AGGREGATE_RATING_V2 = "AGGREGATE_RATING_V2"
    ARTICLE_V2 = "ARTICLE_V2"
    ASSESS_ACTION_V2 = "ASSESS_ACTION_V2"
    AUDIO_OBJECT_V2 = "AUDIO_OBJECT_V2"
    BASIC_INTERACTION_V2 = "BASIC_INTERACTION_V2"
    BLOG_POSTING_V2 = "BLOG_POSTING_V2"
    BLOG_V2 = "BLOG_V2"
    BOOK_V2 = "BOOK_V2"
    BUY_ACTION_V2 = "BUY_ACTION_V2"
    CHECK_IN_ACTION_V2 = "CHECK_IN_ACTION_V2"
    CHECKIN_V2 = "CHECKIN_V2"
    COLLEXION_V2 = "COLLEXION_V2"
    COMMENT_ACTION_V2 = "COMMENT_ACTION_V2"
    COMMENT_V2 = "COMMENT_V2"
    COMMUNICATE_ACTION_V2 = "COMMUNICATE_ACTION_V2"
    CONSUME_ACTION_V2 = "CONSUME_ACTION_V2"
    CREATE_ACTION_V2 = "CREATE_ACTION_V2"
    CREATIVE_WORK_V2 = "CREATIVE_WORK_V2"
    DISCOVER_ACTION_V2 = "DISCOVER_ACTION_V2"
    DOCUMENT_OBJECT_V2 = "DOCUMENT_OBJECT_V2"
    DRAWING_OBJECT_V2 = "DRAWING_OBJECT_V2"
    DRIVE_OBJECT_V2 = "DRIVE_OBJECT_V2"
    EMOTISHARE_V2 = "EMOTISHARE_V2"
    ENTRY_POINT_V2 = "ENTRY_POINT_V2"
    EVENT_TIME_V2 = "EVENT_TIME_V2"
    EVENT_V2 = "EVENT_V2"
    FILE_OBJECT_V2 = "FILE_OBJECT_V2"
    FIND_ACTION_V2 = "FIND_ACTION_V2"
    FINANCIAL_QUOTE_V2 = "FINANCIAL_QUOTE_V2"
    FORM_OBJECT_V2 = "FORM_OBJECT_V2"
    GEO_COORDINATES_V2 = "GEO_COORDINATES_V2"
    GOOGLE_OFFER_V2 = "GOOGLE_OFFER_V2"
    HANGOUT_CHAT_MESSAGE = "HANGOUT_CHAT_MESSAGE"
    HANGOUT_QUOTE = "HANGOUT_QUOTE"
    HANGOUT_V2 = "HANGOUT_V2"
    HOA_PLUS_EVENT_V2 = "HOA_PLUS_EVENT_V2"
    IMAGE_OBJECT_V2 = "IMAGE_OBJECT_V2"
    INTERACT_ACTION_V2 = "INTERACT_ACTION_V2"
    INTERACTION_V2 = "INTERACTION_V2"
    LISTEN_ACTION_V2 = "LISTEN_ACTION_V2"
    LOCAL_BUSINESS_V2 = "LOCAL_BUSINESS_V2"
    LOCAL_PLUS_PHOTO_ALBUM_V2 = "LOCAL_PLUS_PHOTO_ALBUM_V2"
    MAGAZINE_V2 = "MAGAZINE_V2"
    MEDIA_OBJECT_V2 = "MEDIA_OBJECT_V2"
    MOBILE_APPLICATION_V2 = "MOBILE_APPLICATION_V2"
    MOVIE_V2 = "MOVIE_V2"
    MUSIC_ALBUM_V2 = "MUSIC_ALBUM_V2"
    MUSIC_GROUP_V2 = "MUSIC_GROUP_V2"
    MUSIC_PLAYLIST_V2 = "MUSIC_PLAYLIST_V2"
    MUSIC_RECORDING_V2 = "MUSIC_RECORDING_V2"
    NEWS_ARTICLE_V2 = "NEWS_ARTICLE_V2"
    OFFER_V2 = "OFFER_V2"
    ORGANIZATION_V2 = "ORGANIZATION_V2"
    ORGANIZE_ACTION_V2 = "ORGANIZE_ACTION_V2"
    PERSON_V2 = "PERSON_V2"
    PLACE_REVIEW_V2 = "PLACE_REVIEW_V2"
    PLACE_V2 = "PLACE_V2"
    PLAN_ACTION_V2 = "PLAN_ACTION_V2"
    PLAY_MUSIC_ALBUM_V2 = "PLAY_MUSIC_ALBUM_V2"
    PLAY_MUSIC_TRACK_V2 = "PLAY_MUSIC_TRACK_V2"
    PLAY_OBJECT_V2 = "PLAY_OBJECT_V2"
    PLUS_AUDIO_V2 = "PLUS_AUDIO_V2"
    PLUS_EVENT_V2 = "PLUS_EVENT_V2"
    PLUS_MEDIA_COLLECTION_V2 = "PLUS_MEDIA_COLLECTION_V2"
    PLUS_MEDIA_OBJECT_V2 = "PLUS_MEDIA_OBJECT_V2"
    PLUS_PAGE_V2 = "PLUS_PAGE_V2"
    PLUS_PHOTOS_ADDED_TO_COLLECTION_V2 = "PLUS_PHOTOS_ADDED_TO_COLLECTION_V2"
    PLUS_PHOTO_ALBUM_V2 = "PLUS_PHOTO_ALBUM_V2"
    PLUS_PHOTO_COLLECTION_V2 = "PLUS_PHOTO_COLLECTION_V2"
    PLUS_PHOTO_V2 = "PLUS_PHOTO_V2"
    PLUS_POST_V2 = "PLUS_POST_V2"
    PLUS_RESHARE_V2 = "PLUS_RESHARE_V2"
    PLUS_SOFTWARE_APPLICATION_V2 = "PLUS_SOFTWARE_APPLICATION_V2"
    POLL_OPTION_V2 = "POLL_OPTION_V2"
    POLL_V2 = "POLL_V2"
    POSTAL_ADDRESS_V2 = "POSTAL_ADDRESS_V2"
    PRESENTATION_OBJECT_V2 = "PRESENTATION_OBJECT_V2"
    PRODUCT_REVIEW_V2 = "PRODUCT_REVIEW_V2"
    RATING_V2 = "RATING_V2"
    REACT_ACTION_V2 = "REACT_ACTION_V2"
    RESERVATION_V2 = "RESERVATION_V2"
    RESERVE_ACTION_V2 = "RESERVE_ACTION_V2"
    REVIEW_V2 = "REVIEW_V2"
    REVIEW_ACTION_V2 = "REVIEW_ACTION_V2"
    SOFTWARE_APPLICATION_V2 = "SOFTWARE_APPLICATION_V2"
    SPREADSHEET_OBJECT_V2 = "SPREADSHEET_OBJECT_V2"
    SQUARE_INVITE_V2 = "SQUARE_INVITE_V2"
    SQUARE_V2 = "SQUARE_V2"
    STICKER_V2 = "STICKER_V2"
    STORY_V2 = "STORY_V2"
    THING_V2 = "THING_V2"
    TRADE_ACTION_V2 = "TRADE_ACTION_V2"
    DEPRECATED_TOUR_OBJECT_V2 = "DEPRECATED_TOUR_OBJECT_V2"
    TV_EPISODE_V2 = "TV_EPISODE_V2"
    TV_SERIES_V2 = "TV_SERIES_V2"
    UPDATE_ACTION_V2 = "UPDATE_ACTION_V2"
    VIEW_ACTION_V2 = "VIEW_ACTION_V2"
    VIDEO_OBJECT_V2 = "VIDEO_OBJECT_V2"
    VIDEO_GALLERY_V2 = "VIDEO_GALLERY_V2"
    WANT_ACTION_V2 = "WANT_ACTION_V2"
    WEB_PAGE_V2 = "WEB_PAGE_V2"
    WRITE_ACTION_V2 = "WRITE_ACTION_V2"
    YOUTUBE_CHANNEL_V2 = "YOUTUBE_CHANNEL_V2"
    GOOGLE_USER_PHOTO_V2 = "GOOGLE_USER_PHOTO_V2"
    GOOGLE_USER_PHOTO_ALBUM = "GOOGLE_USER_PHOTO_ALBUM"
    GOOGLE_PHOTO_RECIPE = "GOOGLE_PHOTO_RECIPE"
    THING = "THING"
    CREATIVE_WORK = "CREATIVE_WORK"
    EVENT = "EVENT"
    INTANGIBLE = "INTANGIBLE"
    ORGANIZATION = "ORGANIZATION"
    PERSON = "PERSON"
    PLACE = "PLACE"
    PRODUCT = "PRODUCT"
    ARTICLE = "ARTICLE"
    BLOG_POSTING = "BLOG_POSTING"
    NEWS_ARTICLE = "NEWS_ARTICLE"
    SCHOLARLY_ARTICLE = "SCHOLARLY_ARTICLE"
    BLOG = "BLOG"
    BOOK = "BOOK"
    COMMENT = "COMMENT"
    ITEM_LIST = "ITEM_LIST"
    MAP = "MAP"
    MEDIA_OBJECT = "MEDIA_OBJECT"
    AUDIO_OBJECT = "AUDIO_OBJECT"
    IMAGE_OBJECT = "IMAGE_OBJECT"
    MUSIC_VIDEO_OBJECT = "MUSIC_VIDEO_OBJECT"
    VIDEO_OBJECT = "VIDEO_OBJECT"
    MOVIE = "MOVIE"
    MUSIC_PLAYLIST = "MUSIC_PLAYLIST"
    MUSIC_ALBUM = "MUSIC_ALBUM"
    MUSIC_RECORDING = "MUSIC_RECORDING"
    PAINTING = "PAINTING"
    PHOTOGRAPH = "PHOTOGRAPH"
    RECIPE = "RECIPE"
    REVIEW = "REVIEW"
    SCULPTURE = "SCULPTURE"
    SOFTWARE_APPLICATION = "SOFTWARE_APPLICATION"
    MOBILE_APPLICATION = "MOBILE_APPLICATION"
    WEB_APPLICATION = "WEB_APPLICATION"
    TV_EPISODE = "TV_EPISODE"
    TV_SEASON = "TV_SEASON"
    TV_SERIES = "TV_SERIES"
    WEB_PAGE = "WEB_PAGE"
    ABOUT_PAGE = "ABOUT_PAGE"
    CHECKOUT_PAGE = "CHECKOUT_PAGE"
    COLLECTION_PAGE = "COLLECTION_PAGE"
    IMAGE_GALLERY = "IMAGE_GALLERY"
    VIDEO_GALLERY = "VIDEO_GALLERY"
    CONTACT_PAGE = "CONTACT_PAGE"
    ITEM_PAGE = "ITEM_PAGE"
    PROFILE_PAGE = "PROFILE_PAGE"
    SEARCH_RESULTS_PAGE = "SEARCH_RESULTS_PAGE"
    WEB_PAGE_ELEMENT = "WEB_PAGE_ELEMENT"
    SITE_NAVIGATION_ELEMENT = "SITE_NAVIGATION_ELEMENT"
    TABLE = "TABLE"
    WP_AD_BLOCK = "WP_AD_BLOCK"
    WP_FOOTER = "WP_FOOTER"
    WP_HEADER = "WP_HEADER"
    WP_SIDEBAR = "WP_SIDEBAR"
    APP_INVITE = "APP_INVITE"
    EMOTISHARE = "EMOTISHARE"
    BUSINESS_EVENT = "BUSINESS_EVENT"
    CHILDRENS_EVENT = "CHILDRENS_EVENT"
    COMEDY_EVENT = "COMEDY_EVENT"
    DANCE_EVENT = "DANCE_EVENT"
    EDUCATION_EVENT = "EDUCATION_EVENT"
    FESTIVAL = "FESTIVAL"
    FOOD_EVENT = "FOOD_EVENT"
    LITERARY_EVENT = "LITERARY_EVENT"
    MUSIC_EVENT = "MUSIC_EVENT"
    SALE_EVENT = "SALE_EVENT"
    SOCIAL_EVENT = "SOCIAL_EVENT"
    SPORTS_EVENT = "SPORTS_EVENT"
    THEATER_EVENT = "THEATER_EVENT"
    VISUAL_ARTS_EVENT = "VISUAL_ARTS_EVENT"
    RESERVATION = "RESERVATION"
    TRAVEL_EVENT = "TRAVEL_EVENT"
    CORPORATION = "CORPORATION"
    EDUCATIONAL_ORGANIZATION = "EDUCATIONAL_ORGANIZATION"
    COLLEGE_OR_UNIVERSITY = "COLLEGE_OR_UNIVERSITY"
    ELEMENTARY_SCHOOL = "ELEMENTARY_SCHOOL"
    HIGH_SCHOOL = "HIGH_SCHOOL"
    MIDDLE_SCHOOL = "MIDDLE_SCHOOL"
    PRESCHOOL = "PRESCHOOL"
    SCHOOL = "SCHOOL"
    GOVERNMENT_ORGANIZATION = "GOVERNMENT_ORGANIZATION"
    LOCAL_BUSINESS = "LOCAL_BUSINESS"
    ANIMAL_SHELTER = "ANIMAL_SHELTER"
    AUTOMOTIVE_BUSINESS = "AUTOMOTIVE_BUSINESS"
    AUTO_BODY_SHOP = "AUTO_BODY_SHOP"
    AUTO_DEALER = "AUTO_DEALER"
    AUTO_PARTS_STORE = "AUTO_PARTS_STORE"
    AUTO_RENTAL = "AUTO_RENTAL"
    AUTO_REPAIR = "AUTO_REPAIR"
    AUTO_WASH = "AUTO_WASH"
    GAS_STATION = "GAS_STATION"
    MOTORCYCLE_DEALER = "MOTORCYCLE_DEALER"
    MOTORCYCLE_REPAIR = "MOTORCYCLE_REPAIR"
    CHILD_CARE = "CHILD_CARE"
    DRY_CLEANING_OR_LAUNDRY = "DRY_CLEANING_OR_LAUNDRY"
    EMERGENCY_SERVICE = "EMERGENCY_SERVICE"
    FIRE_STATION = "FIRE_STATION"
    HOSPITAL = "HOSPITAL"
    POLICE_STATION = "POLICE_STATION"
    EMPLOYMENT_AGENGY = "EMPLOYMENT_AGENGY"
    ENTERTAINMENT_BUSINESS = "ENTERTAINMENT_BUSINESS"
    ADULT_ENTERTAINMENT = "ADULT_ENTERTAINMENT"
    AMUSEMENT_PARK = "AMUSEMENT_PARK"
    ART_GALLERY = "ART_GALLERY"
    CASINO = "CASINO"
    COMEDY_CLUB = "COMEDY_CLUB"
    MOVIE_THEATER = "MOVIE_THEATER"
    NIGHT_CLUB = "NIGHT_CLUB"
    FINANCIAL_SERVICE = "FINANCIAL_SERVICE"
    ACCOUNTING_SERVICE = "ACCOUNTING_SERVICE"
    AUTOMATED_TELLER = "AUTOMATED_TELLER"
    BANK_OR_CREDIT_UNION = "BANK_OR_CREDIT_UNION"
    INSURANCE_AGENCY = "INSURANCE_AGENCY"
    FOOD_ESTABLISHMENT = "FOOD_ESTABLISHMENT"
    BAKERY = "BAKERY"
    BAR_OR_PUB = "BAR_OR_PUB"
    BREWERY = "BREWERY"
    CAFE_OR_COFFEE_SHOP = "CAFE_OR_COFFEE_SHOP"
    FAST_FOOD_RESTAURANT = "FAST_FOOD_RESTAURANT"
    ICE_CREAM_SHOP = "ICE_CREAM_SHOP"
    RESTAURANT = "RESTAURANT"
    WINERY = "WINERY"
    GOVERNMENT_OFFICE = "GOVERNMENT_OFFICE"
    POST_OFFICE = "POST_OFFICE"
    HEALTH_AND_BEAUTY_BUSINESS = "HEALTH_AND_BEAUTY_BUSINESS"
    BEAUTY_SALON = "BEAUTY_SALON"
    DAY_SPA = "DAY_SPA"
    HAIR_SALON = "HAIR_SALON"
    HEALTH_CLUB = "HEALTH_CLUB"
    NAIL_SALON = "NAIL_SALON"
    TATTOO_PARLOR = "TATTOO_PARLOR"
    HOME_AND_CONSTRUCTION_BUSINESS = "HOME_AND_CONSTRUCTION_BUSINESS"
    ELECTRICIAN = "ELECTRICIAN"
    GENERAL_CONTRACTOR = "GENERAL_CONTRACTOR"
    HVAC_BUSINESS = "HVAC_BUSINESS"
    HOUSE_PAINTER = "HOUSE_PAINTER"
    LOCKSMITH = "LOCKSMITH"
    MOVING_COMPANY = "MOVING_COMPANY"
    PLUMBER = "PLUMBER"
    ROOFING_CONTRACTOR = "ROOFING_CONTRACTOR"
    INTERNET_CAFE = "INTERNET_CAFE"
    LIBRARY = "LIBRARY"
    LODGING_BUSINESS = "LODGING_BUSINESS"
    BED_AND_BREAKFAST = "BED_AND_BREAKFAST"
    HOSTEL = "HOSTEL"
    HOTEL = "HOTEL"
    MOTEL = "MOTEL"
    MEDICAL_ORGANIZATION = "MEDICAL_ORGANIZATION"
    DENTIST = "DENTIST"
    MEDICAL_CLINIC = "MEDICAL_CLINIC"
    OPTICIAN = "OPTICIAN"
    PHARMACY = "PHARMACY"
    PHYSICIAN = "PHYSICIAN"
    VETERINARY_CARE = "VETERINARY_CARE"
    PROFESSIONAL_SERVICE = "PROFESSIONAL_SERVICE"
    ATTORNEY = "ATTORNEY"
    NOTARY = "NOTARY"
    RADIO_STATION = "RADIO_STATION"
    REAL_ESTATE_AGENT = "REAL_ESTATE_AGENT"
    RECYCLING_CENTER = "RECYCLING_CENTER"
    SELF_STORAGE = "SELF_STORAGE"
    SHOPPING_CENTER = "SHOPPING_CENTER"
    SPORTS_ACTIVITY_LOCATION = "SPORTS_ACTIVITY_LOCATION"
    BOWLING_ALLEY = "BOWLING_ALLEY"
    EXERCISE_GYM = "EXERCISE_GYM"
    GOLF_COURSE = "GOLF_COURSE"
    PUBLIC_SWIMMING_POOL = "PUBLIC_SWIMMING_POOL"
    SKI_RESORT = "SKI_RESORT"
    SPORTS_CLUB = "SPORTS_CLUB"
    STADIUM_OR_ARENA = "STADIUM_OR_ARENA"
    TENNIS_COMPLEX = "TENNIS_COMPLEX"
    STORE = "STORE"
    BIKE_STORE = "BIKE_STORE"
    BOOK_STORE = "BOOK_STORE"
    CLOTHING_STORE = "CLOTHING_STORE"
    COMPUTER_STORE = "COMPUTER_STORE"
    CONVENIENCE_STORE = "CONVENIENCE_STORE"
    DEPARTMENT_STORE = "DEPARTMENT_STORE"
    ELECTRONICS_STORE = "ELECTRONICS_STORE"
    FLORIST = "FLORIST"
    FURNITURE_STORE = "FURNITURE_STORE"
    GARDEN_STORE = "GARDEN_STORE"
    GROCERY_STORE = "GROCERY_STORE"
    HARDWARE_STORE = "HARDWARE_STORE"
    HOBBY_SHOP = "HOBBY_SHOP"
    HOME_GOODS_STORE = "HOME_GOODS_STORE"
    JEWELRY_STORE = "JEWELRY_STORE"
    LIQUOR_STORE = "LIQUOR_STORE"
    MENS_CLOTHING_STORE = "MENS_CLOTHING_STORE"
    MOBILE_PHONE_STORE = "MOBILE_PHONE_STORE"
    MOVIE_RENTAL_STORE = "MOVIE_RENTAL_STORE"
    MUSIC_STORE = "MUSIC_STORE"
    OFFICE_EQUIPMENT_STORE = "OFFICE_EQUIPMENT_STORE"
    OUTLET_STORE = "OUTLET_STORE"
    PAWN_SHOP = "PAWN_SHOP"
    PET_STORE = "PET_STORE"
    SHOE_STORE = "SHOE_STORE"
    SPORTING_GOODS_STORE = "SPORTING_GOODS_STORE"
    TIRE_SHOP = "TIRE_SHOP"
    TOY_STORE = "TOY_STORE"
    WHOLESALE_STORE = "WHOLESALE_STORE"
    TELEVISION_STATION = "TELEVISION_STATION"
    TOURIST_INFORMATION_CENTER = "TOURIST_INFORMATION_CENTER"
    TRAVEL_AGENCY = "TRAVEL_AGENCY"
    PERFORMING_GROUP = "PERFORMING_GROUP"
    MUSIC_GROUP = "MUSIC_GROUP"
    ADMINISTRATIVE_AREA = "ADMINISTRATIVE_AREA"
    CITY = "CITY"
    COUNTRY = "COUNTRY"
    STATE = "STATE"
    CIVIC_STRUCTURE = "CIVIC_STRUCTURE"
    AIRPORT = "AIRPORT"
    AQUARIUM = "AQUARIUM"
    BEACH = "BEACH"
    BUS_STATION = "BUS_STATION"
    BUS_STOP = "BUS_STOP"
    CAMPGROUND = "CAMPGROUND"
    CEMETERY = "CEMETERY"
    CREMATORIUM = "CREMATORIUM"
    EVENT_VENUE = "EVENT_VENUE"
    GOVERNMENT_BUILDING = "GOVERNMENT_BUILDING"
    CITY_HALL = "CITY_HALL"
    COURTHOUSE = "COURTHOUSE"
    DEFENCE_ESTABLISHMENT = "DEFENCE_ESTABLISHMENT"
    EMBASSY = "EMBASSY"
    LEGISLATIVE_BUILDING = "LEGISLATIVE_BUILDING"
    MUSEUM = "MUSEUM"
    MUSIC_VENUE = "MUSIC_VENUE"
    PARK = "PARK"
    PARKING_FACILITY = "PARKING_FACILITY"
    PERFORMING_ARTS_THEATER = "PERFORMING_ARTS_THEATER"
    PLACE_OF_WORSHIP = "PLACE_OF_WORSHIP"
    BUDDHIST_TEMPLE = "BUDDHIST_TEMPLE"
    CATHOLIC_CHURCH = "CATHOLIC_CHURCH"
    CHURCH = "CHURCH"
    HINDU_TEMPLE = "HINDU_TEMPLE"
    MOSQUE = "MOSQUE"
    SYNAGOGUE = "SYNAGOGUE"
    PLAYGROUND = "PLAYGROUND"
    R_V_PARK = "R_V_PARK"
    RESIDENCE = "RESIDENCE"
    APARTMENT_COMPLEX = "APARTMENT_COMPLEX"
    GATED_RESIDENCE_COMMUNITY = "GATED_RESIDENCE_COMMUNITY"
    SINGLE_FAMILY_RESIDENCE = "SINGLE_FAMILY_RESIDENCE"
    TOURIST_ATTRACTION = "TOURIST_ATTRACTION"
    SUBWAY_STATION = "SUBWAY_STATION"
    TAXI_STAND = "TAXI_STAND"
    TRAIN_STATION = "TRAIN_STATION"
    ZOO = "ZOO"
    LANDFORM = "LANDFORM"
    BODY_OF_WATER = "BODY_OF_WATER"
    CANAL = "CANAL"
    LAKE_BODY_OF_WATER = "LAKE_BODY_OF_WATER"
    OCEAN_BODY_OF_WATER = "OCEAN_BODY_OF_WATER"
    POND = "POND"
    RESERVOIR = "RESERVOIR"
    RIVER_BODY_OF_WATER = "RIVER_BODY_OF_WATER"
    SEA_BODY_OF_WATER = "SEA_BODY_OF_WATER"
    WATERFALL = "WATERFALL"
    CONTINENT = "CONTINENT"
    MOUNTAIN = "MOUNTAIN"
    VOLCANO = "VOLCANO"
    LANDMARKS_OR_HISTORICAL_BUILDINGS = "LANDMARKS_OR_HISTORICAL_BUILDINGS"
    USER_INTERACTION = "USER_INTERACTION"
    USER_PLUS_ONES = "USER_PLUS_ONES"
    ENUMERATION = "ENUMERATION"
    BOOK_FORMAT_TYPE = "BOOK_FORMAT_TYPE"
    ITEM_AVAILABILITY = "ITEM_AVAILABILITY"
    OFFER_ITEM_CONDITION = "OFFER_ITEM_CONDITION"
    JOB_POSTING = "JOB_POSTING"
    LANGUAGE = "LANGUAGE"
    OFFER = "OFFER"
    QUANTITY = "QUANTITY"
    DISTANCE = "DISTANCE"
    DURATION = "DURATION"
    ENERGY = "ENERGY"
    MASS = "MASS"
    RATING = "RATING"
    AGGREGATE_RATING = "AGGREGATE_RATING"
    STRUCTURED_VALUE = "STRUCTURED_VALUE"
    CONTACT_POINT = "CONTACT_POINT"
    POSTAL_ADDRESS = "POSTAL_ADDRESS"
    GEO_COORDINATES = "GEO_COORDINATES"
    GEO_SHAPE = "GEO_SHAPE"
    NUTRITION_INFORMATION = "NUTRITION_INFORMATION"
    PRESENTATION_OBJECT = "PRESENTATION_OBJECT"
    DOCUMENT_OBJECT = "DOCUMENT_OBJECT"
    SPREADSHEET_OBJECT = "SPREADSHEET_OBJECT"
    FORM_OBJECT = "FORM_OBJECT"
    DRAWING_OBJECT = "DRAWING_OBJECT"
    PLACE_REVIEW = "PLACE_REVIEW"
    FILE_OBJECT = "FILE_OBJECT"
    PLAY_MUSIC_TRACK = "PLAY_MUSIC_TRACK"
    PLAY_MUSIC_ALBUM = "PLAY_MUSIC_ALBUM"
    MAGAZINE = "MAGAZINE"
    CAROUSEL_FRAME = "CAROUSEL_FRAME"
    PLUS_EVENT = "PLUS_EVENT"
    HANGOUT = "HANGOUT"
    HANGOUT_BROADCAST = "HANGOUT_BROADCAST"
    HANGOUT_CONSUMER = "HANGOUT_CONSUMER"
    CHECKIN = "CHECKIN"
    EXAMPLE_OBJECT = "EXAMPLE_OBJECT"
    SQUARE = "SQUARE"
    SQUARE_INVITE = "SQUARE_INVITE"
    PLUS_PHOTO = "PLUS_PHOTO"
    PLUS_PHOTO_ALBUM = "PLUS_PHOTO_ALBUM"
    LOCAL_PLUS_PHOTO_ALBUM = "LOCAL_PLUS_PHOTO_ALBUM"
    PRODUCT_REVIEW = "PRODUCT_REVIEW"
    FINANCIAL_QUOTE = "FINANCIAL_QUOTE"
    DEPRECATED_TOUR_OBJECT = "DEPRECATED_TOUR_OBJECT"
    PLUS_PAGE = "PLUS_PAGE"
    GOOGLE_CHART = "GOOGLE_CHART"
    PLUS_PHOTOS_ADDED_TO_COLLECTION = "PLUS_PHOTOS_ADDED_TO_COLLECTION"
    RECOMMENDED_PEOPLE = "RECOMMENDED_PEOPLE"
    PLUS_POST = "PLUS_POST"
    DATE = "DATE"
    DRIVE_OBJECT_COLLECTION = "DRIVE_OBJECT_COLLECTION"
    NEWS_MEDIA_ORGANIZATION = "NEWS_MEDIA_ORGANIZATION"
    DYNAMITE_ATTACHMENT_METADATA = "DYNAMITE_ATTACHMENT_METADATA"
    DYNAMITE_MESSAGE_METADATA = "DYNAMITE_MESSAGE_METADATA"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        action_v2: typing.Callable[[], T_Result],
        add_action_v2: typing.Callable[[], T_Result],
        aggregate_rating_v2: typing.Callable[[], T_Result],
        article_v2: typing.Callable[[], T_Result],
        assess_action_v2: typing.Callable[[], T_Result],
        audio_object_v2: typing.Callable[[], T_Result],
        basic_interaction_v2: typing.Callable[[], T_Result],
        blog_posting_v2: typing.Callable[[], T_Result],
        blog_v2: typing.Callable[[], T_Result],
        book_v2: typing.Callable[[], T_Result],
        buy_action_v2: typing.Callable[[], T_Result],
        check_in_action_v2: typing.Callable[[], T_Result],
        checkin_v2: typing.Callable[[], T_Result],
        collexion_v2: typing.Callable[[], T_Result],
        comment_action_v2: typing.Callable[[], T_Result],
        comment_v2: typing.Callable[[], T_Result],
        communicate_action_v2: typing.Callable[[], T_Result],
        consume_action_v2: typing.Callable[[], T_Result],
        create_action_v2: typing.Callable[[], T_Result],
        creative_work_v2: typing.Callable[[], T_Result],
        discover_action_v2: typing.Callable[[], T_Result],
        document_object_v2: typing.Callable[[], T_Result],
        drawing_object_v2: typing.Callable[[], T_Result],
        drive_object_v2: typing.Callable[[], T_Result],
        emotishare_v2: typing.Callable[[], T_Result],
        entry_point_v2: typing.Callable[[], T_Result],
        event_time_v2: typing.Callable[[], T_Result],
        event_v2: typing.Callable[[], T_Result],
        file_object_v2: typing.Callable[[], T_Result],
        find_action_v2: typing.Callable[[], T_Result],
        financial_quote_v2: typing.Callable[[], T_Result],
        form_object_v2: typing.Callable[[], T_Result],
        geo_coordinates_v2: typing.Callable[[], T_Result],
        google_offer_v2: typing.Callable[[], T_Result],
        hangout_chat_message: typing.Callable[[], T_Result],
        hangout_quote: typing.Callable[[], T_Result],
        hangout_v2: typing.Callable[[], T_Result],
        hoa_plus_event_v2: typing.Callable[[], T_Result],
        image_object_v2: typing.Callable[[], T_Result],
        interact_action_v2: typing.Callable[[], T_Result],
        interaction_v2: typing.Callable[[], T_Result],
        listen_action_v2: typing.Callable[[], T_Result],
        local_business_v2: typing.Callable[[], T_Result],
        local_plus_photo_album_v2: typing.Callable[[], T_Result],
        magazine_v2: typing.Callable[[], T_Result],
        media_object_v2: typing.Callable[[], T_Result],
        mobile_application_v2: typing.Callable[[], T_Result],
        movie_v2: typing.Callable[[], T_Result],
        music_album_v2: typing.Callable[[], T_Result],
        music_group_v2: typing.Callable[[], T_Result],
        music_playlist_v2: typing.Callable[[], T_Result],
        music_recording_v2: typing.Callable[[], T_Result],
        news_article_v2: typing.Callable[[], T_Result],
        offer_v2: typing.Callable[[], T_Result],
        organization_v2: typing.Callable[[], T_Result],
        organize_action_v2: typing.Callable[[], T_Result],
        person_v2: typing.Callable[[], T_Result],
        place_review_v2: typing.Callable[[], T_Result],
        place_v2: typing.Callable[[], T_Result],
        plan_action_v2: typing.Callable[[], T_Result],
        play_music_album_v2: typing.Callable[[], T_Result],
        play_music_track_v2: typing.Callable[[], T_Result],
        play_object_v2: typing.Callable[[], T_Result],
        plus_audio_v2: typing.Callable[[], T_Result],
        plus_event_v2: typing.Callable[[], T_Result],
        plus_media_collection_v2: typing.Callable[[], T_Result],
        plus_media_object_v2: typing.Callable[[], T_Result],
        plus_page_v2: typing.Callable[[], T_Result],
        plus_photos_added_to_collection_v2: typing.Callable[[], T_Result],
        plus_photo_album_v2: typing.Callable[[], T_Result],
        plus_photo_collection_v2: typing.Callable[[], T_Result],
        plus_photo_v2: typing.Callable[[], T_Result],
        plus_post_v2: typing.Callable[[], T_Result],
        plus_reshare_v2: typing.Callable[[], T_Result],
        plus_software_application_v2: typing.Callable[[], T_Result],
        poll_option_v2: typing.Callable[[], T_Result],
        poll_v2: typing.Callable[[], T_Result],
        postal_address_v2: typing.Callable[[], T_Result],
        presentation_object_v2: typing.Callable[[], T_Result],
        product_review_v2: typing.Callable[[], T_Result],
        rating_v2: typing.Callable[[], T_Result],
        react_action_v2: typing.Callable[[], T_Result],
        reservation_v2: typing.Callable[[], T_Result],
        reserve_action_v2: typing.Callable[[], T_Result],
        review_v2: typing.Callable[[], T_Result],
        review_action_v2: typing.Callable[[], T_Result],
        software_application_v2: typing.Callable[[], T_Result],
        spreadsheet_object_v2: typing.Callable[[], T_Result],
        square_invite_v2: typing.Callable[[], T_Result],
        square_v2: typing.Callable[[], T_Result],
        sticker_v2: typing.Callable[[], T_Result],
        story_v2: typing.Callable[[], T_Result],
        thing_v2: typing.Callable[[], T_Result],
        trade_action_v2: typing.Callable[[], T_Result],
        deprecated_tour_object_v2: typing.Callable[[], T_Result],
        tv_episode_v2: typing.Callable[[], T_Result],
        tv_series_v2: typing.Callable[[], T_Result],
        update_action_v2: typing.Callable[[], T_Result],
        view_action_v2: typing.Callable[[], T_Result],
        video_object_v2: typing.Callable[[], T_Result],
        video_gallery_v2: typing.Callable[[], T_Result],
        want_action_v2: typing.Callable[[], T_Result],
        web_page_v2: typing.Callable[[], T_Result],
        write_action_v2: typing.Callable[[], T_Result],
        youtube_channel_v2: typing.Callable[[], T_Result],
        google_user_photo_v2: typing.Callable[[], T_Result],
        google_user_photo_album: typing.Callable[[], T_Result],
        google_photo_recipe: typing.Callable[[], T_Result],
        thing: typing.Callable[[], T_Result],
        creative_work: typing.Callable[[], T_Result],
        event: typing.Callable[[], T_Result],
        intangible: typing.Callable[[], T_Result],
        organization: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
        place: typing.Callable[[], T_Result],
        product: typing.Callable[[], T_Result],
        article: typing.Callable[[], T_Result],
        blog_posting: typing.Callable[[], T_Result],
        news_article: typing.Callable[[], T_Result],
        scholarly_article: typing.Callable[[], T_Result],
        blog: typing.Callable[[], T_Result],
        book: typing.Callable[[], T_Result],
        comment: typing.Callable[[], T_Result],
        item_list: typing.Callable[[], T_Result],
        map_: typing.Callable[[], T_Result],
        media_object: typing.Callable[[], T_Result],
        audio_object: typing.Callable[[], T_Result],
        image_object: typing.Callable[[], T_Result],
        music_video_object: typing.Callable[[], T_Result],
        video_object: typing.Callable[[], T_Result],
        movie: typing.Callable[[], T_Result],
        music_playlist: typing.Callable[[], T_Result],
        music_album: typing.Callable[[], T_Result],
        music_recording: typing.Callable[[], T_Result],
        painting: typing.Callable[[], T_Result],
        photograph: typing.Callable[[], T_Result],
        recipe: typing.Callable[[], T_Result],
        review: typing.Callable[[], T_Result],
        sculpture: typing.Callable[[], T_Result],
        software_application: typing.Callable[[], T_Result],
        mobile_application: typing.Callable[[], T_Result],
        web_application: typing.Callable[[], T_Result],
        tv_episode: typing.Callable[[], T_Result],
        tv_season: typing.Callable[[], T_Result],
        tv_series: typing.Callable[[], T_Result],
        web_page: typing.Callable[[], T_Result],
        about_page: typing.Callable[[], T_Result],
        checkout_page: typing.Callable[[], T_Result],
        collection_page: typing.Callable[[], T_Result],
        image_gallery: typing.Callable[[], T_Result],
        video_gallery: typing.Callable[[], T_Result],
        contact_page: typing.Callable[[], T_Result],
        item_page: typing.Callable[[], T_Result],
        profile_page: typing.Callable[[], T_Result],
        search_results_page: typing.Callable[[], T_Result],
        web_page_element: typing.Callable[[], T_Result],
        site_navigation_element: typing.Callable[[], T_Result],
        table: typing.Callable[[], T_Result],
        wp_ad_block: typing.Callable[[], T_Result],
        wp_footer: typing.Callable[[], T_Result],
        wp_header: typing.Callable[[], T_Result],
        wp_sidebar: typing.Callable[[], T_Result],
        app_invite: typing.Callable[[], T_Result],
        emotishare: typing.Callable[[], T_Result],
        business_event: typing.Callable[[], T_Result],
        childrens_event: typing.Callable[[], T_Result],
        comedy_event: typing.Callable[[], T_Result],
        dance_event: typing.Callable[[], T_Result],
        education_event: typing.Callable[[], T_Result],
        festival: typing.Callable[[], T_Result],
        food_event: typing.Callable[[], T_Result],
        literary_event: typing.Callable[[], T_Result],
        music_event: typing.Callable[[], T_Result],
        sale_event: typing.Callable[[], T_Result],
        social_event: typing.Callable[[], T_Result],
        sports_event: typing.Callable[[], T_Result],
        theater_event: typing.Callable[[], T_Result],
        visual_arts_event: typing.Callable[[], T_Result],
        reservation: typing.Callable[[], T_Result],
        travel_event: typing.Callable[[], T_Result],
        corporation: typing.Callable[[], T_Result],
        educational_organization: typing.Callable[[], T_Result],
        college_or_university: typing.Callable[[], T_Result],
        elementary_school: typing.Callable[[], T_Result],
        high_school: typing.Callable[[], T_Result],
        middle_school: typing.Callable[[], T_Result],
        preschool: typing.Callable[[], T_Result],
        school: typing.Callable[[], T_Result],
        government_organization: typing.Callable[[], T_Result],
        local_business: typing.Callable[[], T_Result],
        animal_shelter: typing.Callable[[], T_Result],
        automotive_business: typing.Callable[[], T_Result],
        auto_body_shop: typing.Callable[[], T_Result],
        auto_dealer: typing.Callable[[], T_Result],
        auto_parts_store: typing.Callable[[], T_Result],
        auto_rental: typing.Callable[[], T_Result],
        auto_repair: typing.Callable[[], T_Result],
        auto_wash: typing.Callable[[], T_Result],
        gas_station: typing.Callable[[], T_Result],
        motorcycle_dealer: typing.Callable[[], T_Result],
        motorcycle_repair: typing.Callable[[], T_Result],
        child_care: typing.Callable[[], T_Result],
        dry_cleaning_or_laundry: typing.Callable[[], T_Result],
        emergency_service: typing.Callable[[], T_Result],
        fire_station: typing.Callable[[], T_Result],
        hospital: typing.Callable[[], T_Result],
        police_station: typing.Callable[[], T_Result],
        employment_agengy: typing.Callable[[], T_Result],
        entertainment_business: typing.Callable[[], T_Result],
        adult_entertainment: typing.Callable[[], T_Result],
        amusement_park: typing.Callable[[], T_Result],
        art_gallery: typing.Callable[[], T_Result],
        casino: typing.Callable[[], T_Result],
        comedy_club: typing.Callable[[], T_Result],
        movie_theater: typing.Callable[[], T_Result],
        night_club: typing.Callable[[], T_Result],
        financial_service: typing.Callable[[], T_Result],
        accounting_service: typing.Callable[[], T_Result],
        automated_teller: typing.Callable[[], T_Result],
        bank_or_credit_union: typing.Callable[[], T_Result],
        insurance_agency: typing.Callable[[], T_Result],
        food_establishment: typing.Callable[[], T_Result],
        bakery: typing.Callable[[], T_Result],
        bar_or_pub: typing.Callable[[], T_Result],
        brewery: typing.Callable[[], T_Result],
        cafe_or_coffee_shop: typing.Callable[[], T_Result],
        fast_food_restaurant: typing.Callable[[], T_Result],
        ice_cream_shop: typing.Callable[[], T_Result],
        restaurant: typing.Callable[[], T_Result],
        winery: typing.Callable[[], T_Result],
        government_office: typing.Callable[[], T_Result],
        post_office: typing.Callable[[], T_Result],
        health_and_beauty_business: typing.Callable[[], T_Result],
        beauty_salon: typing.Callable[[], T_Result],
        day_spa: typing.Callable[[], T_Result],
        hair_salon: typing.Callable[[], T_Result],
        health_club: typing.Callable[[], T_Result],
        nail_salon: typing.Callable[[], T_Result],
        tattoo_parlor: typing.Callable[[], T_Result],
        home_and_construction_business: typing.Callable[[], T_Result],
        electrician: typing.Callable[[], T_Result],
        general_contractor: typing.Callable[[], T_Result],
        hvac_business: typing.Callable[[], T_Result],
        house_painter: typing.Callable[[], T_Result],
        locksmith: typing.Callable[[], T_Result],
        moving_company: typing.Callable[[], T_Result],
        plumber: typing.Callable[[], T_Result],
        roofing_contractor: typing.Callable[[], T_Result],
        internet_cafe: typing.Callable[[], T_Result],
        library: typing.Callable[[], T_Result],
        lodging_business: typing.Callable[[], T_Result],
        bed_and_breakfast: typing.Callable[[], T_Result],
        hostel: typing.Callable[[], T_Result],
        hotel: typing.Callable[[], T_Result],
        motel: typing.Callable[[], T_Result],
        medical_organization: typing.Callable[[], T_Result],
        dentist: typing.Callable[[], T_Result],
        medical_clinic: typing.Callable[[], T_Result],
        optician: typing.Callable[[], T_Result],
        pharmacy: typing.Callable[[], T_Result],
        physician: typing.Callable[[], T_Result],
        veterinary_care: typing.Callable[[], T_Result],
        professional_service: typing.Callable[[], T_Result],
        attorney: typing.Callable[[], T_Result],
        notary: typing.Callable[[], T_Result],
        radio_station: typing.Callable[[], T_Result],
        real_estate_agent: typing.Callable[[], T_Result],
        recycling_center: typing.Callable[[], T_Result],
        self_storage: typing.Callable[[], T_Result],
        shopping_center: typing.Callable[[], T_Result],
        sports_activity_location: typing.Callable[[], T_Result],
        bowling_alley: typing.Callable[[], T_Result],
        exercise_gym: typing.Callable[[], T_Result],
        golf_course: typing.Callable[[], T_Result],
        public_swimming_pool: typing.Callable[[], T_Result],
        ski_resort: typing.Callable[[], T_Result],
        sports_club: typing.Callable[[], T_Result],
        stadium_or_arena: typing.Callable[[], T_Result],
        tennis_complex: typing.Callable[[], T_Result],
        store: typing.Callable[[], T_Result],
        bike_store: typing.Callable[[], T_Result],
        book_store: typing.Callable[[], T_Result],
        clothing_store: typing.Callable[[], T_Result],
        computer_store: typing.Callable[[], T_Result],
        convenience_store: typing.Callable[[], T_Result],
        department_store: typing.Callable[[], T_Result],
        electronics_store: typing.Callable[[], T_Result],
        florist: typing.Callable[[], T_Result],
        furniture_store: typing.Callable[[], T_Result],
        garden_store: typing.Callable[[], T_Result],
        grocery_store: typing.Callable[[], T_Result],
        hardware_store: typing.Callable[[], T_Result],
        hobby_shop: typing.Callable[[], T_Result],
        home_goods_store: typing.Callable[[], T_Result],
        jewelry_store: typing.Callable[[], T_Result],
        liquor_store: typing.Callable[[], T_Result],
        mens_clothing_store: typing.Callable[[], T_Result],
        mobile_phone_store: typing.Callable[[], T_Result],
        movie_rental_store: typing.Callable[[], T_Result],
        music_store: typing.Callable[[], T_Result],
        office_equipment_store: typing.Callable[[], T_Result],
        outlet_store: typing.Callable[[], T_Result],
        pawn_shop: typing.Callable[[], T_Result],
        pet_store: typing.Callable[[], T_Result],
        shoe_store: typing.Callable[[], T_Result],
        sporting_goods_store: typing.Callable[[], T_Result],
        tire_shop: typing.Callable[[], T_Result],
        toy_store: typing.Callable[[], T_Result],
        wholesale_store: typing.Callable[[], T_Result],
        television_station: typing.Callable[[], T_Result],
        tourist_information_center: typing.Callable[[], T_Result],
        travel_agency: typing.Callable[[], T_Result],
        performing_group: typing.Callable[[], T_Result],
        music_group: typing.Callable[[], T_Result],
        administrative_area: typing.Callable[[], T_Result],
        city: typing.Callable[[], T_Result],
        country: typing.Callable[[], T_Result],
        state: typing.Callable[[], T_Result],
        civic_structure: typing.Callable[[], T_Result],
        airport: typing.Callable[[], T_Result],
        aquarium: typing.Callable[[], T_Result],
        beach: typing.Callable[[], T_Result],
        bus_station: typing.Callable[[], T_Result],
        bus_stop: typing.Callable[[], T_Result],
        campground: typing.Callable[[], T_Result],
        cemetery: typing.Callable[[], T_Result],
        crematorium: typing.Callable[[], T_Result],
        event_venue: typing.Callable[[], T_Result],
        government_building: typing.Callable[[], T_Result],
        city_hall: typing.Callable[[], T_Result],
        courthouse: typing.Callable[[], T_Result],
        defence_establishment: typing.Callable[[], T_Result],
        embassy: typing.Callable[[], T_Result],
        legislative_building: typing.Callable[[], T_Result],
        museum: typing.Callable[[], T_Result],
        music_venue: typing.Callable[[], T_Result],
        park: typing.Callable[[], T_Result],
        parking_facility: typing.Callable[[], T_Result],
        performing_arts_theater: typing.Callable[[], T_Result],
        place_of_worship: typing.Callable[[], T_Result],
        buddhist_temple: typing.Callable[[], T_Result],
        catholic_church: typing.Callable[[], T_Result],
        church: typing.Callable[[], T_Result],
        hindu_temple: typing.Callable[[], T_Result],
        mosque: typing.Callable[[], T_Result],
        synagogue: typing.Callable[[], T_Result],
        playground: typing.Callable[[], T_Result],
        r_v_park: typing.Callable[[], T_Result],
        residence: typing.Callable[[], T_Result],
        apartment_complex: typing.Callable[[], T_Result],
        gated_residence_community: typing.Callable[[], T_Result],
        single_family_residence: typing.Callable[[], T_Result],
        tourist_attraction: typing.Callable[[], T_Result],
        subway_station: typing.Callable[[], T_Result],
        taxi_stand: typing.Callable[[], T_Result],
        train_station: typing.Callable[[], T_Result],
        zoo: typing.Callable[[], T_Result],
        landform: typing.Callable[[], T_Result],
        body_of_water: typing.Callable[[], T_Result],
        canal: typing.Callable[[], T_Result],
        lake_body_of_water: typing.Callable[[], T_Result],
        ocean_body_of_water: typing.Callable[[], T_Result],
        pond: typing.Callable[[], T_Result],
        reservoir: typing.Callable[[], T_Result],
        river_body_of_water: typing.Callable[[], T_Result],
        sea_body_of_water: typing.Callable[[], T_Result],
        waterfall: typing.Callable[[], T_Result],
        continent: typing.Callable[[], T_Result],
        mountain: typing.Callable[[], T_Result],
        volcano: typing.Callable[[], T_Result],
        landmarks_or_historical_buildings: typing.Callable[[], T_Result],
        user_interaction: typing.Callable[[], T_Result],
        user_plus_ones: typing.Callable[[], T_Result],
        enumeration: typing.Callable[[], T_Result],
        book_format_type: typing.Callable[[], T_Result],
        item_availability: typing.Callable[[], T_Result],
        offer_item_condition: typing.Callable[[], T_Result],
        job_posting: typing.Callable[[], T_Result],
        language: typing.Callable[[], T_Result],
        offer: typing.Callable[[], T_Result],
        quantity: typing.Callable[[], T_Result],
        distance: typing.Callable[[], T_Result],
        duration: typing.Callable[[], T_Result],
        energy: typing.Callable[[], T_Result],
        mass: typing.Callable[[], T_Result],
        rating: typing.Callable[[], T_Result],
        aggregate_rating: typing.Callable[[], T_Result],
        structured_value: typing.Callable[[], T_Result],
        contact_point: typing.Callable[[], T_Result],
        postal_address: typing.Callable[[], T_Result],
        geo_coordinates: typing.Callable[[], T_Result],
        geo_shape: typing.Callable[[], T_Result],
        nutrition_information: typing.Callable[[], T_Result],
        presentation_object: typing.Callable[[], T_Result],
        document_object: typing.Callable[[], T_Result],
        spreadsheet_object: typing.Callable[[], T_Result],
        form_object: typing.Callable[[], T_Result],
        drawing_object: typing.Callable[[], T_Result],
        place_review: typing.Callable[[], T_Result],
        file_object: typing.Callable[[], T_Result],
        play_music_track: typing.Callable[[], T_Result],
        play_music_album: typing.Callable[[], T_Result],
        magazine: typing.Callable[[], T_Result],
        carousel_frame: typing.Callable[[], T_Result],
        plus_event: typing.Callable[[], T_Result],
        hangout: typing.Callable[[], T_Result],
        hangout_broadcast: typing.Callable[[], T_Result],
        hangout_consumer: typing.Callable[[], T_Result],
        checkin: typing.Callable[[], T_Result],
        example_object: typing.Callable[[], T_Result],
        square: typing.Callable[[], T_Result],
        square_invite: typing.Callable[[], T_Result],
        plus_photo: typing.Callable[[], T_Result],
        plus_photo_album: typing.Callable[[], T_Result],
        local_plus_photo_album: typing.Callable[[], T_Result],
        product_review: typing.Callable[[], T_Result],
        financial_quote: typing.Callable[[], T_Result],
        deprecated_tour_object: typing.Callable[[], T_Result],
        plus_page: typing.Callable[[], T_Result],
        google_chart: typing.Callable[[], T_Result],
        plus_photos_added_to_collection: typing.Callable[[], T_Result],
        recommended_people: typing.Callable[[], T_Result],
        plus_post: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        drive_object_collection: typing.Callable[[], T_Result],
        news_media_organization: typing.Callable[[], T_Result],
        dynamite_attachment_metadata: typing.Callable[[], T_Result],
        dynamite_message_metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmbedsEmbedClientItemTypeItem.UNKNOWN:
            return unknown()
        if self is EmbedsEmbedClientItemTypeItem.ACTION_V2:
            return action_v2()
        if self is EmbedsEmbedClientItemTypeItem.ADD_ACTION_V2:
            return add_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.AGGREGATE_RATING_V2:
            return aggregate_rating_v2()
        if self is EmbedsEmbedClientItemTypeItem.ARTICLE_V2:
            return article_v2()
        if self is EmbedsEmbedClientItemTypeItem.ASSESS_ACTION_V2:
            return assess_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.AUDIO_OBJECT_V2:
            return audio_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.BASIC_INTERACTION_V2:
            return basic_interaction_v2()
        if self is EmbedsEmbedClientItemTypeItem.BLOG_POSTING_V2:
            return blog_posting_v2()
        if self is EmbedsEmbedClientItemTypeItem.BLOG_V2:
            return blog_v2()
        if self is EmbedsEmbedClientItemTypeItem.BOOK_V2:
            return book_v2()
        if self is EmbedsEmbedClientItemTypeItem.BUY_ACTION_V2:
            return buy_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.CHECK_IN_ACTION_V2:
            return check_in_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.CHECKIN_V2:
            return checkin_v2()
        if self is EmbedsEmbedClientItemTypeItem.COLLEXION_V2:
            return collexion_v2()
        if self is EmbedsEmbedClientItemTypeItem.COMMENT_ACTION_V2:
            return comment_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.COMMENT_V2:
            return comment_v2()
        if self is EmbedsEmbedClientItemTypeItem.COMMUNICATE_ACTION_V2:
            return communicate_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.CONSUME_ACTION_V2:
            return consume_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.CREATE_ACTION_V2:
            return create_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.CREATIVE_WORK_V2:
            return creative_work_v2()
        if self is EmbedsEmbedClientItemTypeItem.DISCOVER_ACTION_V2:
            return discover_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.DOCUMENT_OBJECT_V2:
            return document_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.DRAWING_OBJECT_V2:
            return drawing_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.DRIVE_OBJECT_V2:
            return drive_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.EMOTISHARE_V2:
            return emotishare_v2()
        if self is EmbedsEmbedClientItemTypeItem.ENTRY_POINT_V2:
            return entry_point_v2()
        if self is EmbedsEmbedClientItemTypeItem.EVENT_TIME_V2:
            return event_time_v2()
        if self is EmbedsEmbedClientItemTypeItem.EVENT_V2:
            return event_v2()
        if self is EmbedsEmbedClientItemTypeItem.FILE_OBJECT_V2:
            return file_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.FIND_ACTION_V2:
            return find_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.FINANCIAL_QUOTE_V2:
            return financial_quote_v2()
        if self is EmbedsEmbedClientItemTypeItem.FORM_OBJECT_V2:
            return form_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.GEO_COORDINATES_V2:
            return geo_coordinates_v2()
        if self is EmbedsEmbedClientItemTypeItem.GOOGLE_OFFER_V2:
            return google_offer_v2()
        if self is EmbedsEmbedClientItemTypeItem.HANGOUT_CHAT_MESSAGE:
            return hangout_chat_message()
        if self is EmbedsEmbedClientItemTypeItem.HANGOUT_QUOTE:
            return hangout_quote()
        if self is EmbedsEmbedClientItemTypeItem.HANGOUT_V2:
            return hangout_v2()
        if self is EmbedsEmbedClientItemTypeItem.HOA_PLUS_EVENT_V2:
            return hoa_plus_event_v2()
        if self is EmbedsEmbedClientItemTypeItem.IMAGE_OBJECT_V2:
            return image_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.INTERACT_ACTION_V2:
            return interact_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.INTERACTION_V2:
            return interaction_v2()
        if self is EmbedsEmbedClientItemTypeItem.LISTEN_ACTION_V2:
            return listen_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.LOCAL_BUSINESS_V2:
            return local_business_v2()
        if self is EmbedsEmbedClientItemTypeItem.LOCAL_PLUS_PHOTO_ALBUM_V2:
            return local_plus_photo_album_v2()
        if self is EmbedsEmbedClientItemTypeItem.MAGAZINE_V2:
            return magazine_v2()
        if self is EmbedsEmbedClientItemTypeItem.MEDIA_OBJECT_V2:
            return media_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.MOBILE_APPLICATION_V2:
            return mobile_application_v2()
        if self is EmbedsEmbedClientItemTypeItem.MOVIE_V2:
            return movie_v2()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_ALBUM_V2:
            return music_album_v2()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_GROUP_V2:
            return music_group_v2()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_PLAYLIST_V2:
            return music_playlist_v2()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_RECORDING_V2:
            return music_recording_v2()
        if self is EmbedsEmbedClientItemTypeItem.NEWS_ARTICLE_V2:
            return news_article_v2()
        if self is EmbedsEmbedClientItemTypeItem.OFFER_V2:
            return offer_v2()
        if self is EmbedsEmbedClientItemTypeItem.ORGANIZATION_V2:
            return organization_v2()
        if self is EmbedsEmbedClientItemTypeItem.ORGANIZE_ACTION_V2:
            return organize_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.PERSON_V2:
            return person_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLACE_REVIEW_V2:
            return place_review_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLACE_V2:
            return place_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLAN_ACTION_V2:
            return plan_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLAY_MUSIC_ALBUM_V2:
            return play_music_album_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLAY_MUSIC_TRACK_V2:
            return play_music_track_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLAY_OBJECT_V2:
            return play_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_AUDIO_V2:
            return plus_audio_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_EVENT_V2:
            return plus_event_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_MEDIA_COLLECTION_V2:
            return plus_media_collection_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_MEDIA_OBJECT_V2:
            return plus_media_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PAGE_V2:
            return plus_page_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PHOTOS_ADDED_TO_COLLECTION_V2:
            return plus_photos_added_to_collection_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PHOTO_ALBUM_V2:
            return plus_photo_album_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PHOTO_COLLECTION_V2:
            return plus_photo_collection_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PHOTO_V2:
            return plus_photo_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_POST_V2:
            return plus_post_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_RESHARE_V2:
            return plus_reshare_v2()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_SOFTWARE_APPLICATION_V2:
            return plus_software_application_v2()
        if self is EmbedsEmbedClientItemTypeItem.POLL_OPTION_V2:
            return poll_option_v2()
        if self is EmbedsEmbedClientItemTypeItem.POLL_V2:
            return poll_v2()
        if self is EmbedsEmbedClientItemTypeItem.POSTAL_ADDRESS_V2:
            return postal_address_v2()
        if self is EmbedsEmbedClientItemTypeItem.PRESENTATION_OBJECT_V2:
            return presentation_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.PRODUCT_REVIEW_V2:
            return product_review_v2()
        if self is EmbedsEmbedClientItemTypeItem.RATING_V2:
            return rating_v2()
        if self is EmbedsEmbedClientItemTypeItem.REACT_ACTION_V2:
            return react_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.RESERVATION_V2:
            return reservation_v2()
        if self is EmbedsEmbedClientItemTypeItem.RESERVE_ACTION_V2:
            return reserve_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.REVIEW_V2:
            return review_v2()
        if self is EmbedsEmbedClientItemTypeItem.REVIEW_ACTION_V2:
            return review_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.SOFTWARE_APPLICATION_V2:
            return software_application_v2()
        if self is EmbedsEmbedClientItemTypeItem.SPREADSHEET_OBJECT_V2:
            return spreadsheet_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.SQUARE_INVITE_V2:
            return square_invite_v2()
        if self is EmbedsEmbedClientItemTypeItem.SQUARE_V2:
            return square_v2()
        if self is EmbedsEmbedClientItemTypeItem.STICKER_V2:
            return sticker_v2()
        if self is EmbedsEmbedClientItemTypeItem.STORY_V2:
            return story_v2()
        if self is EmbedsEmbedClientItemTypeItem.THING_V2:
            return thing_v2()
        if self is EmbedsEmbedClientItemTypeItem.TRADE_ACTION_V2:
            return trade_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.DEPRECATED_TOUR_OBJECT_V2:
            return deprecated_tour_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.TV_EPISODE_V2:
            return tv_episode_v2()
        if self is EmbedsEmbedClientItemTypeItem.TV_SERIES_V2:
            return tv_series_v2()
        if self is EmbedsEmbedClientItemTypeItem.UPDATE_ACTION_V2:
            return update_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.VIEW_ACTION_V2:
            return view_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.VIDEO_OBJECT_V2:
            return video_object_v2()
        if self is EmbedsEmbedClientItemTypeItem.VIDEO_GALLERY_V2:
            return video_gallery_v2()
        if self is EmbedsEmbedClientItemTypeItem.WANT_ACTION_V2:
            return want_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.WEB_PAGE_V2:
            return web_page_v2()
        if self is EmbedsEmbedClientItemTypeItem.WRITE_ACTION_V2:
            return write_action_v2()
        if self is EmbedsEmbedClientItemTypeItem.YOUTUBE_CHANNEL_V2:
            return youtube_channel_v2()
        if self is EmbedsEmbedClientItemTypeItem.GOOGLE_USER_PHOTO_V2:
            return google_user_photo_v2()
        if self is EmbedsEmbedClientItemTypeItem.GOOGLE_USER_PHOTO_ALBUM:
            return google_user_photo_album()
        if self is EmbedsEmbedClientItemTypeItem.GOOGLE_PHOTO_RECIPE:
            return google_photo_recipe()
        if self is EmbedsEmbedClientItemTypeItem.THING:
            return thing()
        if self is EmbedsEmbedClientItemTypeItem.CREATIVE_WORK:
            return creative_work()
        if self is EmbedsEmbedClientItemTypeItem.EVENT:
            return event()
        if self is EmbedsEmbedClientItemTypeItem.INTANGIBLE:
            return intangible()
        if self is EmbedsEmbedClientItemTypeItem.ORGANIZATION:
            return organization()
        if self is EmbedsEmbedClientItemTypeItem.PERSON:
            return person()
        if self is EmbedsEmbedClientItemTypeItem.PLACE:
            return place()
        if self is EmbedsEmbedClientItemTypeItem.PRODUCT:
            return product()
        if self is EmbedsEmbedClientItemTypeItem.ARTICLE:
            return article()
        if self is EmbedsEmbedClientItemTypeItem.BLOG_POSTING:
            return blog_posting()
        if self is EmbedsEmbedClientItemTypeItem.NEWS_ARTICLE:
            return news_article()
        if self is EmbedsEmbedClientItemTypeItem.SCHOLARLY_ARTICLE:
            return scholarly_article()
        if self is EmbedsEmbedClientItemTypeItem.BLOG:
            return blog()
        if self is EmbedsEmbedClientItemTypeItem.BOOK:
            return book()
        if self is EmbedsEmbedClientItemTypeItem.COMMENT:
            return comment()
        if self is EmbedsEmbedClientItemTypeItem.ITEM_LIST:
            return item_list()
        if self is EmbedsEmbedClientItemTypeItem.MAP:
            return map_()
        if self is EmbedsEmbedClientItemTypeItem.MEDIA_OBJECT:
            return media_object()
        if self is EmbedsEmbedClientItemTypeItem.AUDIO_OBJECT:
            return audio_object()
        if self is EmbedsEmbedClientItemTypeItem.IMAGE_OBJECT:
            return image_object()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_VIDEO_OBJECT:
            return music_video_object()
        if self is EmbedsEmbedClientItemTypeItem.VIDEO_OBJECT:
            return video_object()
        if self is EmbedsEmbedClientItemTypeItem.MOVIE:
            return movie()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_PLAYLIST:
            return music_playlist()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_ALBUM:
            return music_album()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_RECORDING:
            return music_recording()
        if self is EmbedsEmbedClientItemTypeItem.PAINTING:
            return painting()
        if self is EmbedsEmbedClientItemTypeItem.PHOTOGRAPH:
            return photograph()
        if self is EmbedsEmbedClientItemTypeItem.RECIPE:
            return recipe()
        if self is EmbedsEmbedClientItemTypeItem.REVIEW:
            return review()
        if self is EmbedsEmbedClientItemTypeItem.SCULPTURE:
            return sculpture()
        if self is EmbedsEmbedClientItemTypeItem.SOFTWARE_APPLICATION:
            return software_application()
        if self is EmbedsEmbedClientItemTypeItem.MOBILE_APPLICATION:
            return mobile_application()
        if self is EmbedsEmbedClientItemTypeItem.WEB_APPLICATION:
            return web_application()
        if self is EmbedsEmbedClientItemTypeItem.TV_EPISODE:
            return tv_episode()
        if self is EmbedsEmbedClientItemTypeItem.TV_SEASON:
            return tv_season()
        if self is EmbedsEmbedClientItemTypeItem.TV_SERIES:
            return tv_series()
        if self is EmbedsEmbedClientItemTypeItem.WEB_PAGE:
            return web_page()
        if self is EmbedsEmbedClientItemTypeItem.ABOUT_PAGE:
            return about_page()
        if self is EmbedsEmbedClientItemTypeItem.CHECKOUT_PAGE:
            return checkout_page()
        if self is EmbedsEmbedClientItemTypeItem.COLLECTION_PAGE:
            return collection_page()
        if self is EmbedsEmbedClientItemTypeItem.IMAGE_GALLERY:
            return image_gallery()
        if self is EmbedsEmbedClientItemTypeItem.VIDEO_GALLERY:
            return video_gallery()
        if self is EmbedsEmbedClientItemTypeItem.CONTACT_PAGE:
            return contact_page()
        if self is EmbedsEmbedClientItemTypeItem.ITEM_PAGE:
            return item_page()
        if self is EmbedsEmbedClientItemTypeItem.PROFILE_PAGE:
            return profile_page()
        if self is EmbedsEmbedClientItemTypeItem.SEARCH_RESULTS_PAGE:
            return search_results_page()
        if self is EmbedsEmbedClientItemTypeItem.WEB_PAGE_ELEMENT:
            return web_page_element()
        if self is EmbedsEmbedClientItemTypeItem.SITE_NAVIGATION_ELEMENT:
            return site_navigation_element()
        if self is EmbedsEmbedClientItemTypeItem.TABLE:
            return table()
        if self is EmbedsEmbedClientItemTypeItem.WP_AD_BLOCK:
            return wp_ad_block()
        if self is EmbedsEmbedClientItemTypeItem.WP_FOOTER:
            return wp_footer()
        if self is EmbedsEmbedClientItemTypeItem.WP_HEADER:
            return wp_header()
        if self is EmbedsEmbedClientItemTypeItem.WP_SIDEBAR:
            return wp_sidebar()
        if self is EmbedsEmbedClientItemTypeItem.APP_INVITE:
            return app_invite()
        if self is EmbedsEmbedClientItemTypeItem.EMOTISHARE:
            return emotishare()
        if self is EmbedsEmbedClientItemTypeItem.BUSINESS_EVENT:
            return business_event()
        if self is EmbedsEmbedClientItemTypeItem.CHILDRENS_EVENT:
            return childrens_event()
        if self is EmbedsEmbedClientItemTypeItem.COMEDY_EVENT:
            return comedy_event()
        if self is EmbedsEmbedClientItemTypeItem.DANCE_EVENT:
            return dance_event()
        if self is EmbedsEmbedClientItemTypeItem.EDUCATION_EVENT:
            return education_event()
        if self is EmbedsEmbedClientItemTypeItem.FESTIVAL:
            return festival()
        if self is EmbedsEmbedClientItemTypeItem.FOOD_EVENT:
            return food_event()
        if self is EmbedsEmbedClientItemTypeItem.LITERARY_EVENT:
            return literary_event()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_EVENT:
            return music_event()
        if self is EmbedsEmbedClientItemTypeItem.SALE_EVENT:
            return sale_event()
        if self is EmbedsEmbedClientItemTypeItem.SOCIAL_EVENT:
            return social_event()
        if self is EmbedsEmbedClientItemTypeItem.SPORTS_EVENT:
            return sports_event()
        if self is EmbedsEmbedClientItemTypeItem.THEATER_EVENT:
            return theater_event()
        if self is EmbedsEmbedClientItemTypeItem.VISUAL_ARTS_EVENT:
            return visual_arts_event()
        if self is EmbedsEmbedClientItemTypeItem.RESERVATION:
            return reservation()
        if self is EmbedsEmbedClientItemTypeItem.TRAVEL_EVENT:
            return travel_event()
        if self is EmbedsEmbedClientItemTypeItem.CORPORATION:
            return corporation()
        if self is EmbedsEmbedClientItemTypeItem.EDUCATIONAL_ORGANIZATION:
            return educational_organization()
        if self is EmbedsEmbedClientItemTypeItem.COLLEGE_OR_UNIVERSITY:
            return college_or_university()
        if self is EmbedsEmbedClientItemTypeItem.ELEMENTARY_SCHOOL:
            return elementary_school()
        if self is EmbedsEmbedClientItemTypeItem.HIGH_SCHOOL:
            return high_school()
        if self is EmbedsEmbedClientItemTypeItem.MIDDLE_SCHOOL:
            return middle_school()
        if self is EmbedsEmbedClientItemTypeItem.PRESCHOOL:
            return preschool()
        if self is EmbedsEmbedClientItemTypeItem.SCHOOL:
            return school()
        if self is EmbedsEmbedClientItemTypeItem.GOVERNMENT_ORGANIZATION:
            return government_organization()
        if self is EmbedsEmbedClientItemTypeItem.LOCAL_BUSINESS:
            return local_business()
        if self is EmbedsEmbedClientItemTypeItem.ANIMAL_SHELTER:
            return animal_shelter()
        if self is EmbedsEmbedClientItemTypeItem.AUTOMOTIVE_BUSINESS:
            return automotive_business()
        if self is EmbedsEmbedClientItemTypeItem.AUTO_BODY_SHOP:
            return auto_body_shop()
        if self is EmbedsEmbedClientItemTypeItem.AUTO_DEALER:
            return auto_dealer()
        if self is EmbedsEmbedClientItemTypeItem.AUTO_PARTS_STORE:
            return auto_parts_store()
        if self is EmbedsEmbedClientItemTypeItem.AUTO_RENTAL:
            return auto_rental()
        if self is EmbedsEmbedClientItemTypeItem.AUTO_REPAIR:
            return auto_repair()
        if self is EmbedsEmbedClientItemTypeItem.AUTO_WASH:
            return auto_wash()
        if self is EmbedsEmbedClientItemTypeItem.GAS_STATION:
            return gas_station()
        if self is EmbedsEmbedClientItemTypeItem.MOTORCYCLE_DEALER:
            return motorcycle_dealer()
        if self is EmbedsEmbedClientItemTypeItem.MOTORCYCLE_REPAIR:
            return motorcycle_repair()
        if self is EmbedsEmbedClientItemTypeItem.CHILD_CARE:
            return child_care()
        if self is EmbedsEmbedClientItemTypeItem.DRY_CLEANING_OR_LAUNDRY:
            return dry_cleaning_or_laundry()
        if self is EmbedsEmbedClientItemTypeItem.EMERGENCY_SERVICE:
            return emergency_service()
        if self is EmbedsEmbedClientItemTypeItem.FIRE_STATION:
            return fire_station()
        if self is EmbedsEmbedClientItemTypeItem.HOSPITAL:
            return hospital()
        if self is EmbedsEmbedClientItemTypeItem.POLICE_STATION:
            return police_station()
        if self is EmbedsEmbedClientItemTypeItem.EMPLOYMENT_AGENGY:
            return employment_agengy()
        if self is EmbedsEmbedClientItemTypeItem.ENTERTAINMENT_BUSINESS:
            return entertainment_business()
        if self is EmbedsEmbedClientItemTypeItem.ADULT_ENTERTAINMENT:
            return adult_entertainment()
        if self is EmbedsEmbedClientItemTypeItem.AMUSEMENT_PARK:
            return amusement_park()
        if self is EmbedsEmbedClientItemTypeItem.ART_GALLERY:
            return art_gallery()
        if self is EmbedsEmbedClientItemTypeItem.CASINO:
            return casino()
        if self is EmbedsEmbedClientItemTypeItem.COMEDY_CLUB:
            return comedy_club()
        if self is EmbedsEmbedClientItemTypeItem.MOVIE_THEATER:
            return movie_theater()
        if self is EmbedsEmbedClientItemTypeItem.NIGHT_CLUB:
            return night_club()
        if self is EmbedsEmbedClientItemTypeItem.FINANCIAL_SERVICE:
            return financial_service()
        if self is EmbedsEmbedClientItemTypeItem.ACCOUNTING_SERVICE:
            return accounting_service()
        if self is EmbedsEmbedClientItemTypeItem.AUTOMATED_TELLER:
            return automated_teller()
        if self is EmbedsEmbedClientItemTypeItem.BANK_OR_CREDIT_UNION:
            return bank_or_credit_union()
        if self is EmbedsEmbedClientItemTypeItem.INSURANCE_AGENCY:
            return insurance_agency()
        if self is EmbedsEmbedClientItemTypeItem.FOOD_ESTABLISHMENT:
            return food_establishment()
        if self is EmbedsEmbedClientItemTypeItem.BAKERY:
            return bakery()
        if self is EmbedsEmbedClientItemTypeItem.BAR_OR_PUB:
            return bar_or_pub()
        if self is EmbedsEmbedClientItemTypeItem.BREWERY:
            return brewery()
        if self is EmbedsEmbedClientItemTypeItem.CAFE_OR_COFFEE_SHOP:
            return cafe_or_coffee_shop()
        if self is EmbedsEmbedClientItemTypeItem.FAST_FOOD_RESTAURANT:
            return fast_food_restaurant()
        if self is EmbedsEmbedClientItemTypeItem.ICE_CREAM_SHOP:
            return ice_cream_shop()
        if self is EmbedsEmbedClientItemTypeItem.RESTAURANT:
            return restaurant()
        if self is EmbedsEmbedClientItemTypeItem.WINERY:
            return winery()
        if self is EmbedsEmbedClientItemTypeItem.GOVERNMENT_OFFICE:
            return government_office()
        if self is EmbedsEmbedClientItemTypeItem.POST_OFFICE:
            return post_office()
        if self is EmbedsEmbedClientItemTypeItem.HEALTH_AND_BEAUTY_BUSINESS:
            return health_and_beauty_business()
        if self is EmbedsEmbedClientItemTypeItem.BEAUTY_SALON:
            return beauty_salon()
        if self is EmbedsEmbedClientItemTypeItem.DAY_SPA:
            return day_spa()
        if self is EmbedsEmbedClientItemTypeItem.HAIR_SALON:
            return hair_salon()
        if self is EmbedsEmbedClientItemTypeItem.HEALTH_CLUB:
            return health_club()
        if self is EmbedsEmbedClientItemTypeItem.NAIL_SALON:
            return nail_salon()
        if self is EmbedsEmbedClientItemTypeItem.TATTOO_PARLOR:
            return tattoo_parlor()
        if self is EmbedsEmbedClientItemTypeItem.HOME_AND_CONSTRUCTION_BUSINESS:
            return home_and_construction_business()
        if self is EmbedsEmbedClientItemTypeItem.ELECTRICIAN:
            return electrician()
        if self is EmbedsEmbedClientItemTypeItem.GENERAL_CONTRACTOR:
            return general_contractor()
        if self is EmbedsEmbedClientItemTypeItem.HVAC_BUSINESS:
            return hvac_business()
        if self is EmbedsEmbedClientItemTypeItem.HOUSE_PAINTER:
            return house_painter()
        if self is EmbedsEmbedClientItemTypeItem.LOCKSMITH:
            return locksmith()
        if self is EmbedsEmbedClientItemTypeItem.MOVING_COMPANY:
            return moving_company()
        if self is EmbedsEmbedClientItemTypeItem.PLUMBER:
            return plumber()
        if self is EmbedsEmbedClientItemTypeItem.ROOFING_CONTRACTOR:
            return roofing_contractor()
        if self is EmbedsEmbedClientItemTypeItem.INTERNET_CAFE:
            return internet_cafe()
        if self is EmbedsEmbedClientItemTypeItem.LIBRARY:
            return library()
        if self is EmbedsEmbedClientItemTypeItem.LODGING_BUSINESS:
            return lodging_business()
        if self is EmbedsEmbedClientItemTypeItem.BED_AND_BREAKFAST:
            return bed_and_breakfast()
        if self is EmbedsEmbedClientItemTypeItem.HOSTEL:
            return hostel()
        if self is EmbedsEmbedClientItemTypeItem.HOTEL:
            return hotel()
        if self is EmbedsEmbedClientItemTypeItem.MOTEL:
            return motel()
        if self is EmbedsEmbedClientItemTypeItem.MEDICAL_ORGANIZATION:
            return medical_organization()
        if self is EmbedsEmbedClientItemTypeItem.DENTIST:
            return dentist()
        if self is EmbedsEmbedClientItemTypeItem.MEDICAL_CLINIC:
            return medical_clinic()
        if self is EmbedsEmbedClientItemTypeItem.OPTICIAN:
            return optician()
        if self is EmbedsEmbedClientItemTypeItem.PHARMACY:
            return pharmacy()
        if self is EmbedsEmbedClientItemTypeItem.PHYSICIAN:
            return physician()
        if self is EmbedsEmbedClientItemTypeItem.VETERINARY_CARE:
            return veterinary_care()
        if self is EmbedsEmbedClientItemTypeItem.PROFESSIONAL_SERVICE:
            return professional_service()
        if self is EmbedsEmbedClientItemTypeItem.ATTORNEY:
            return attorney()
        if self is EmbedsEmbedClientItemTypeItem.NOTARY:
            return notary()
        if self is EmbedsEmbedClientItemTypeItem.RADIO_STATION:
            return radio_station()
        if self is EmbedsEmbedClientItemTypeItem.REAL_ESTATE_AGENT:
            return real_estate_agent()
        if self is EmbedsEmbedClientItemTypeItem.RECYCLING_CENTER:
            return recycling_center()
        if self is EmbedsEmbedClientItemTypeItem.SELF_STORAGE:
            return self_storage()
        if self is EmbedsEmbedClientItemTypeItem.SHOPPING_CENTER:
            return shopping_center()
        if self is EmbedsEmbedClientItemTypeItem.SPORTS_ACTIVITY_LOCATION:
            return sports_activity_location()
        if self is EmbedsEmbedClientItemTypeItem.BOWLING_ALLEY:
            return bowling_alley()
        if self is EmbedsEmbedClientItemTypeItem.EXERCISE_GYM:
            return exercise_gym()
        if self is EmbedsEmbedClientItemTypeItem.GOLF_COURSE:
            return golf_course()
        if self is EmbedsEmbedClientItemTypeItem.PUBLIC_SWIMMING_POOL:
            return public_swimming_pool()
        if self is EmbedsEmbedClientItemTypeItem.SKI_RESORT:
            return ski_resort()
        if self is EmbedsEmbedClientItemTypeItem.SPORTS_CLUB:
            return sports_club()
        if self is EmbedsEmbedClientItemTypeItem.STADIUM_OR_ARENA:
            return stadium_or_arena()
        if self is EmbedsEmbedClientItemTypeItem.TENNIS_COMPLEX:
            return tennis_complex()
        if self is EmbedsEmbedClientItemTypeItem.STORE:
            return store()
        if self is EmbedsEmbedClientItemTypeItem.BIKE_STORE:
            return bike_store()
        if self is EmbedsEmbedClientItemTypeItem.BOOK_STORE:
            return book_store()
        if self is EmbedsEmbedClientItemTypeItem.CLOTHING_STORE:
            return clothing_store()
        if self is EmbedsEmbedClientItemTypeItem.COMPUTER_STORE:
            return computer_store()
        if self is EmbedsEmbedClientItemTypeItem.CONVENIENCE_STORE:
            return convenience_store()
        if self is EmbedsEmbedClientItemTypeItem.DEPARTMENT_STORE:
            return department_store()
        if self is EmbedsEmbedClientItemTypeItem.ELECTRONICS_STORE:
            return electronics_store()
        if self is EmbedsEmbedClientItemTypeItem.FLORIST:
            return florist()
        if self is EmbedsEmbedClientItemTypeItem.FURNITURE_STORE:
            return furniture_store()
        if self is EmbedsEmbedClientItemTypeItem.GARDEN_STORE:
            return garden_store()
        if self is EmbedsEmbedClientItemTypeItem.GROCERY_STORE:
            return grocery_store()
        if self is EmbedsEmbedClientItemTypeItem.HARDWARE_STORE:
            return hardware_store()
        if self is EmbedsEmbedClientItemTypeItem.HOBBY_SHOP:
            return hobby_shop()
        if self is EmbedsEmbedClientItemTypeItem.HOME_GOODS_STORE:
            return home_goods_store()
        if self is EmbedsEmbedClientItemTypeItem.JEWELRY_STORE:
            return jewelry_store()
        if self is EmbedsEmbedClientItemTypeItem.LIQUOR_STORE:
            return liquor_store()
        if self is EmbedsEmbedClientItemTypeItem.MENS_CLOTHING_STORE:
            return mens_clothing_store()
        if self is EmbedsEmbedClientItemTypeItem.MOBILE_PHONE_STORE:
            return mobile_phone_store()
        if self is EmbedsEmbedClientItemTypeItem.MOVIE_RENTAL_STORE:
            return movie_rental_store()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_STORE:
            return music_store()
        if self is EmbedsEmbedClientItemTypeItem.OFFICE_EQUIPMENT_STORE:
            return office_equipment_store()
        if self is EmbedsEmbedClientItemTypeItem.OUTLET_STORE:
            return outlet_store()
        if self is EmbedsEmbedClientItemTypeItem.PAWN_SHOP:
            return pawn_shop()
        if self is EmbedsEmbedClientItemTypeItem.PET_STORE:
            return pet_store()
        if self is EmbedsEmbedClientItemTypeItem.SHOE_STORE:
            return shoe_store()
        if self is EmbedsEmbedClientItemTypeItem.SPORTING_GOODS_STORE:
            return sporting_goods_store()
        if self is EmbedsEmbedClientItemTypeItem.TIRE_SHOP:
            return tire_shop()
        if self is EmbedsEmbedClientItemTypeItem.TOY_STORE:
            return toy_store()
        if self is EmbedsEmbedClientItemTypeItem.WHOLESALE_STORE:
            return wholesale_store()
        if self is EmbedsEmbedClientItemTypeItem.TELEVISION_STATION:
            return television_station()
        if self is EmbedsEmbedClientItemTypeItem.TOURIST_INFORMATION_CENTER:
            return tourist_information_center()
        if self is EmbedsEmbedClientItemTypeItem.TRAVEL_AGENCY:
            return travel_agency()
        if self is EmbedsEmbedClientItemTypeItem.PERFORMING_GROUP:
            return performing_group()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_GROUP:
            return music_group()
        if self is EmbedsEmbedClientItemTypeItem.ADMINISTRATIVE_AREA:
            return administrative_area()
        if self is EmbedsEmbedClientItemTypeItem.CITY:
            return city()
        if self is EmbedsEmbedClientItemTypeItem.COUNTRY:
            return country()
        if self is EmbedsEmbedClientItemTypeItem.STATE:
            return state()
        if self is EmbedsEmbedClientItemTypeItem.CIVIC_STRUCTURE:
            return civic_structure()
        if self is EmbedsEmbedClientItemTypeItem.AIRPORT:
            return airport()
        if self is EmbedsEmbedClientItemTypeItem.AQUARIUM:
            return aquarium()
        if self is EmbedsEmbedClientItemTypeItem.BEACH:
            return beach()
        if self is EmbedsEmbedClientItemTypeItem.BUS_STATION:
            return bus_station()
        if self is EmbedsEmbedClientItemTypeItem.BUS_STOP:
            return bus_stop()
        if self is EmbedsEmbedClientItemTypeItem.CAMPGROUND:
            return campground()
        if self is EmbedsEmbedClientItemTypeItem.CEMETERY:
            return cemetery()
        if self is EmbedsEmbedClientItemTypeItem.CREMATORIUM:
            return crematorium()
        if self is EmbedsEmbedClientItemTypeItem.EVENT_VENUE:
            return event_venue()
        if self is EmbedsEmbedClientItemTypeItem.GOVERNMENT_BUILDING:
            return government_building()
        if self is EmbedsEmbedClientItemTypeItem.CITY_HALL:
            return city_hall()
        if self is EmbedsEmbedClientItemTypeItem.COURTHOUSE:
            return courthouse()
        if self is EmbedsEmbedClientItemTypeItem.DEFENCE_ESTABLISHMENT:
            return defence_establishment()
        if self is EmbedsEmbedClientItemTypeItem.EMBASSY:
            return embassy()
        if self is EmbedsEmbedClientItemTypeItem.LEGISLATIVE_BUILDING:
            return legislative_building()
        if self is EmbedsEmbedClientItemTypeItem.MUSEUM:
            return museum()
        if self is EmbedsEmbedClientItemTypeItem.MUSIC_VENUE:
            return music_venue()
        if self is EmbedsEmbedClientItemTypeItem.PARK:
            return park()
        if self is EmbedsEmbedClientItemTypeItem.PARKING_FACILITY:
            return parking_facility()
        if self is EmbedsEmbedClientItemTypeItem.PERFORMING_ARTS_THEATER:
            return performing_arts_theater()
        if self is EmbedsEmbedClientItemTypeItem.PLACE_OF_WORSHIP:
            return place_of_worship()
        if self is EmbedsEmbedClientItemTypeItem.BUDDHIST_TEMPLE:
            return buddhist_temple()
        if self is EmbedsEmbedClientItemTypeItem.CATHOLIC_CHURCH:
            return catholic_church()
        if self is EmbedsEmbedClientItemTypeItem.CHURCH:
            return church()
        if self is EmbedsEmbedClientItemTypeItem.HINDU_TEMPLE:
            return hindu_temple()
        if self is EmbedsEmbedClientItemTypeItem.MOSQUE:
            return mosque()
        if self is EmbedsEmbedClientItemTypeItem.SYNAGOGUE:
            return synagogue()
        if self is EmbedsEmbedClientItemTypeItem.PLAYGROUND:
            return playground()
        if self is EmbedsEmbedClientItemTypeItem.R_V_PARK:
            return r_v_park()
        if self is EmbedsEmbedClientItemTypeItem.RESIDENCE:
            return residence()
        if self is EmbedsEmbedClientItemTypeItem.APARTMENT_COMPLEX:
            return apartment_complex()
        if self is EmbedsEmbedClientItemTypeItem.GATED_RESIDENCE_COMMUNITY:
            return gated_residence_community()
        if self is EmbedsEmbedClientItemTypeItem.SINGLE_FAMILY_RESIDENCE:
            return single_family_residence()
        if self is EmbedsEmbedClientItemTypeItem.TOURIST_ATTRACTION:
            return tourist_attraction()
        if self is EmbedsEmbedClientItemTypeItem.SUBWAY_STATION:
            return subway_station()
        if self is EmbedsEmbedClientItemTypeItem.TAXI_STAND:
            return taxi_stand()
        if self is EmbedsEmbedClientItemTypeItem.TRAIN_STATION:
            return train_station()
        if self is EmbedsEmbedClientItemTypeItem.ZOO:
            return zoo()
        if self is EmbedsEmbedClientItemTypeItem.LANDFORM:
            return landform()
        if self is EmbedsEmbedClientItemTypeItem.BODY_OF_WATER:
            return body_of_water()
        if self is EmbedsEmbedClientItemTypeItem.CANAL:
            return canal()
        if self is EmbedsEmbedClientItemTypeItem.LAKE_BODY_OF_WATER:
            return lake_body_of_water()
        if self is EmbedsEmbedClientItemTypeItem.OCEAN_BODY_OF_WATER:
            return ocean_body_of_water()
        if self is EmbedsEmbedClientItemTypeItem.POND:
            return pond()
        if self is EmbedsEmbedClientItemTypeItem.RESERVOIR:
            return reservoir()
        if self is EmbedsEmbedClientItemTypeItem.RIVER_BODY_OF_WATER:
            return river_body_of_water()
        if self is EmbedsEmbedClientItemTypeItem.SEA_BODY_OF_WATER:
            return sea_body_of_water()
        if self is EmbedsEmbedClientItemTypeItem.WATERFALL:
            return waterfall()
        if self is EmbedsEmbedClientItemTypeItem.CONTINENT:
            return continent()
        if self is EmbedsEmbedClientItemTypeItem.MOUNTAIN:
            return mountain()
        if self is EmbedsEmbedClientItemTypeItem.VOLCANO:
            return volcano()
        if self is EmbedsEmbedClientItemTypeItem.LANDMARKS_OR_HISTORICAL_BUILDINGS:
            return landmarks_or_historical_buildings()
        if self is EmbedsEmbedClientItemTypeItem.USER_INTERACTION:
            return user_interaction()
        if self is EmbedsEmbedClientItemTypeItem.USER_PLUS_ONES:
            return user_plus_ones()
        if self is EmbedsEmbedClientItemTypeItem.ENUMERATION:
            return enumeration()
        if self is EmbedsEmbedClientItemTypeItem.BOOK_FORMAT_TYPE:
            return book_format_type()
        if self is EmbedsEmbedClientItemTypeItem.ITEM_AVAILABILITY:
            return item_availability()
        if self is EmbedsEmbedClientItemTypeItem.OFFER_ITEM_CONDITION:
            return offer_item_condition()
        if self is EmbedsEmbedClientItemTypeItem.JOB_POSTING:
            return job_posting()
        if self is EmbedsEmbedClientItemTypeItem.LANGUAGE:
            return language()
        if self is EmbedsEmbedClientItemTypeItem.OFFER:
            return offer()
        if self is EmbedsEmbedClientItemTypeItem.QUANTITY:
            return quantity()
        if self is EmbedsEmbedClientItemTypeItem.DISTANCE:
            return distance()
        if self is EmbedsEmbedClientItemTypeItem.DURATION:
            return duration()
        if self is EmbedsEmbedClientItemTypeItem.ENERGY:
            return energy()
        if self is EmbedsEmbedClientItemTypeItem.MASS:
            return mass()
        if self is EmbedsEmbedClientItemTypeItem.RATING:
            return rating()
        if self is EmbedsEmbedClientItemTypeItem.AGGREGATE_RATING:
            return aggregate_rating()
        if self is EmbedsEmbedClientItemTypeItem.STRUCTURED_VALUE:
            return structured_value()
        if self is EmbedsEmbedClientItemTypeItem.CONTACT_POINT:
            return contact_point()
        if self is EmbedsEmbedClientItemTypeItem.POSTAL_ADDRESS:
            return postal_address()
        if self is EmbedsEmbedClientItemTypeItem.GEO_COORDINATES:
            return geo_coordinates()
        if self is EmbedsEmbedClientItemTypeItem.GEO_SHAPE:
            return geo_shape()
        if self is EmbedsEmbedClientItemTypeItem.NUTRITION_INFORMATION:
            return nutrition_information()
        if self is EmbedsEmbedClientItemTypeItem.PRESENTATION_OBJECT:
            return presentation_object()
        if self is EmbedsEmbedClientItemTypeItem.DOCUMENT_OBJECT:
            return document_object()
        if self is EmbedsEmbedClientItemTypeItem.SPREADSHEET_OBJECT:
            return spreadsheet_object()
        if self is EmbedsEmbedClientItemTypeItem.FORM_OBJECT:
            return form_object()
        if self is EmbedsEmbedClientItemTypeItem.DRAWING_OBJECT:
            return drawing_object()
        if self is EmbedsEmbedClientItemTypeItem.PLACE_REVIEW:
            return place_review()
        if self is EmbedsEmbedClientItemTypeItem.FILE_OBJECT:
            return file_object()
        if self is EmbedsEmbedClientItemTypeItem.PLAY_MUSIC_TRACK:
            return play_music_track()
        if self is EmbedsEmbedClientItemTypeItem.PLAY_MUSIC_ALBUM:
            return play_music_album()
        if self is EmbedsEmbedClientItemTypeItem.MAGAZINE:
            return magazine()
        if self is EmbedsEmbedClientItemTypeItem.CAROUSEL_FRAME:
            return carousel_frame()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_EVENT:
            return plus_event()
        if self is EmbedsEmbedClientItemTypeItem.HANGOUT:
            return hangout()
        if self is EmbedsEmbedClientItemTypeItem.HANGOUT_BROADCAST:
            return hangout_broadcast()
        if self is EmbedsEmbedClientItemTypeItem.HANGOUT_CONSUMER:
            return hangout_consumer()
        if self is EmbedsEmbedClientItemTypeItem.CHECKIN:
            return checkin()
        if self is EmbedsEmbedClientItemTypeItem.EXAMPLE_OBJECT:
            return example_object()
        if self is EmbedsEmbedClientItemTypeItem.SQUARE:
            return square()
        if self is EmbedsEmbedClientItemTypeItem.SQUARE_INVITE:
            return square_invite()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PHOTO:
            return plus_photo()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PHOTO_ALBUM:
            return plus_photo_album()
        if self is EmbedsEmbedClientItemTypeItem.LOCAL_PLUS_PHOTO_ALBUM:
            return local_plus_photo_album()
        if self is EmbedsEmbedClientItemTypeItem.PRODUCT_REVIEW:
            return product_review()
        if self is EmbedsEmbedClientItemTypeItem.FINANCIAL_QUOTE:
            return financial_quote()
        if self is EmbedsEmbedClientItemTypeItem.DEPRECATED_TOUR_OBJECT:
            return deprecated_tour_object()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PAGE:
            return plus_page()
        if self is EmbedsEmbedClientItemTypeItem.GOOGLE_CHART:
            return google_chart()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_PHOTOS_ADDED_TO_COLLECTION:
            return plus_photos_added_to_collection()
        if self is EmbedsEmbedClientItemTypeItem.RECOMMENDED_PEOPLE:
            return recommended_people()
        if self is EmbedsEmbedClientItemTypeItem.PLUS_POST:
            return plus_post()
        if self is EmbedsEmbedClientItemTypeItem.DATE:
            return date()
        if self is EmbedsEmbedClientItemTypeItem.DRIVE_OBJECT_COLLECTION:
            return drive_object_collection()
        if self is EmbedsEmbedClientItemTypeItem.NEWS_MEDIA_ORGANIZATION:
            return news_media_organization()
        if self is EmbedsEmbedClientItemTypeItem.DYNAMITE_ATTACHMENT_METADATA:
            return dynamite_attachment_metadata()
        if self is EmbedsEmbedClientItemTypeItem.DYNAMITE_MESSAGE_METADATA:
            return dynamite_message_metadata()
