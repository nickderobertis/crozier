

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeDiscoveryLegosLegosSemanticRelationshipContextType(enum.StrEnum):
    """
    The type of semantic relationship between the document and the entity. This allows one to retrieve vertical-specific fine-grained information about the document.
    """

    UNKNOWN_CONTEXT_TYPE = "UNKNOWN_CONTEXT_TYPE"
    MUSIC_RECORDING_CLUSTER = "MUSIC_RECORDING_CLUSTER"
    MUSIC_EXACT_RECORDING = "MUSIC_EXACT_RECORDING"
    MUSIC_PRIMARY_RECORDING = "MUSIC_PRIMARY_RECORDING"
    MUSIC_RECORDING_ARTIST = "MUSIC_RECORDING_ARTIST"
    MUSIC_FEATURED_ARTIST = "MUSIC_FEATURED_ARTIST"
    MUSIC_GENERATED_REMIX_ARTIST = "MUSIC_GENERATED_REMIX_ARTIST"
    MUSIC_COMPOSITION = "MUSIC_COMPOSITION"
    MUSIC_ORIGINAL_ARTIST_OF_COVER = "MUSIC_ORIGINAL_ARTIST_OF_COVER"
    MUSIC_ORIGINAL_RECORDING_CLUSTER_OF_COVER = "MUSIC_ORIGINAL_RECORDING_CLUSTER_OF_COVER"
    MUSIC_OFFICIAL_VIDEO = "MUSIC_OFFICIAL_VIDEO"
    MUSIC_OFFICIAL_AUDIO = "MUSIC_OFFICIAL_AUDIO"
    MUSIC_OFFICIAL_EXACT_RECORDING_WITHOUT_CLUSTER = "MUSIC_OFFICIAL_EXACT_RECORDING_WITHOUT_CLUSTER"
    MUSIC_LYRICS_VIDEO = "MUSIC_LYRICS_VIDEO"
    MUSIC_LIVE_RECORDING = "MUSIC_LIVE_RECORDING"
    MUSIC_REMIX_RECORDING = "MUSIC_REMIX_RECORDING"
    MUSIC_KARAOKE_VERSION = "MUSIC_KARAOKE_VERSION"
    MUSIC_INSTRUMENTAL_RECORDING = "MUSIC_INSTRUMENTAL_RECORDING"
    MUSIC_REMIX_ARTIST = "MUSIC_REMIX_ARTIST"
    MUSIC_BOLLYWOOD_ACTOR = "MUSIC_BOLLYWOOD_ACTOR"
    MUSIC_UGC_SONG = "MUSIC_UGC_SONG"
    MUSIC_ART_TRACK_OR_PREMIUM_CLAIM = "MUSIC_ART_TRACK_OR_PREMIUM_CLAIM"
    SHORT_VIDEO_BACKGROUND_MUSIC = "SHORT_VIDEO_BACKGROUND_MUSIC"
    SHORT_VIDEO_BACKGROUND_MUSIC_COMPOSITION = "SHORT_VIDEO_BACKGROUND_MUSIC_COMPOSITION"
    SHORT_VIDEO_BACKGROUND_MUSIC_EXACT_RECORDING = "SHORT_VIDEO_BACKGROUND_MUSIC_EXACT_RECORDING"
    MUSIC_BASS_TOP_LEVEL_GENRE = "MUSIC_BASS_TOP_LEVEL_GENRE"
    MUSIC_BASS_SUBGENRE = "MUSIC_BASS_SUBGENRE"
    CREATOR_OFFICIAL_CHANNEL = "CREATOR_OFFICIAL_CHANNEL"
    CREATOR_VEVO_SINGLE_CHANNEL = "CREATOR_VEVO_SINGLE_CHANNEL"
    CREATOR_OTHER_SINGLE_CHANNEL = "CREATOR_OTHER_SINGLE_CHANNEL"
    CREATOR_MULTIPLE_CHANNEL = "CREATOR_MULTIPLE_CHANNEL"
    TV_SHOW_FOOTAGE = "TV_SHOW_FOOTAGE"
    TV_SHOW_GENRE = "TV_SHOW_GENRE"
    MOVIE_GENRE = "MOVIE_GENRE"
    GAMING_TOP_VIDEO_GAME = "GAMING_TOP_VIDEO_GAME"
    GAMING_IS_ITEM_EQUIPPED_BY = "GAMING_IS_ITEM_EQUIPPED_BY"
    GAMING_IS_ITEM_USED_BY = "GAMING_IS_ITEM_USED_BY"
    GAMING_IS_ALLIED_CHARACTER_OF = "GAMING_IS_ALLIED_CHARACTER_OF"
    GAMING_IS_CHARACTER_CONTROLLED_BY = "GAMING_IS_CHARACTER_CONTROLLED_BY"
    LEGOS_OVERRIDE_LIVE_SPORTS = "LEGOS_OVERRIDE_LIVE_SPORTS"
    KG_SOCIAL_MEDIA_PROFILE = "KG_SOCIAL_MEDIA_PROFILE"
    PERSON_CREATOR = "PERSON_CREATOR"
    PREMIUM_TVOD_MOVIE = "PREMIUM_TVOD_MOVIE"
    PREMIUM_AVOD_MOVIE = "PREMIUM_AVOD_MOVIE"
    PREMIUM_TVOD_SHOW = "PREMIUM_TVOD_SHOW"
    PREMIUM_MOVIE_ACTOR = "PREMIUM_MOVIE_ACTOR"
    PREMIUM_MOVIE_DIRECTOR = "PREMIUM_MOVIE_DIRECTOR"
    PREMIUM_MOVIE_GENRE = "PREMIUM_MOVIE_GENRE"
    PUBLIC_FIGURE_UPLOADER = "PUBLIC_FIGURE_UPLOADER"
    PUBLIC_FIGURE_ABOUT = "PUBLIC_FIGURE_ABOUT"
    RESPONSIBILITY_CLARIFICATION_NEEDED = "RESPONSIBILITY_CLARIFICATION_NEEDED"
    CLARIFY_TFX_MODEL = "CLARIFY_TFX_MODEL"
    DENORM_VIDEO_GAME_TO_VIDEO_GAME_GENRES = "DENORM_VIDEO_GAME_TO_VIDEO_GAME_GENRES"
    DENORM_VIDEO_GAME_TO_VIDEO_GAME_SERIES = "DENORM_VIDEO_GAME_TO_VIDEO_GAME_SERIES"
    DENORM_PRODUCT_LINE_TO_BRAND = "DENORM_PRODUCT_LINE_TO_BRAND"
    DENORM_ORGANIZATION_TO_BRAND = "DENORM_ORGANIZATION_TO_BRAND"
    DENORM_PODCAST_SERIES_TO_PODCAST = "DENORM_PODCAST_SERIES_TO_PODCAST"
    DENORM_COVID_VACCINE = "DENORM_COVID_VACCINE"
    DENORM_PRODUCT_TO_DOMINANT_PRODUCT_CATEGORY = "DENORM_PRODUCT_TO_DOMINANT_PRODUCT_CATEGORY"
    DENORM_PRODUCT_TO_PRODUCT_CATEGORY = "DENORM_PRODUCT_TO_PRODUCT_CATEGORY"
    DENORMALIZATIONS = "DENORMALIZATIONS"
    SHOPPING_PRODUCT = "SHOPPING_PRODUCT"
    SHOPPING_PRODUCT_LINE = "SHOPPING_PRODUCT_LINE"
    SHOPPING_BRAND = "SHOPPING_BRAND"
    SHOPPING_CATEGORY = "SHOPPING_CATEGORY"
    CREATOR_SHOPPING_PRODUCT = "CREATOR_SHOPPING_PRODUCT"
    VSU_SHOPPING_PRODUCT = "VSU_SHOPPING_PRODUCT"
    GEO_TYPE_RESTAURANT_OR_CAFE = "GEO_TYPE_RESTAURANT_OR_CAFE"
    GEO_TYPE_ESTABLISHMENT_POI = "GEO_TYPE_ESTABLISHMENT_POI"
    GEO_TYPES_COLLECTION_TRAVEL_AND_TOURISM = "GEO_TYPES_COLLECTION_TRAVEL_AND_TOURISM"
    GEO_TYPE_ENTERTAINMENT_AND_RECREATION = "GEO_TYPE_ENTERTAINMENT_AND_RECREATION"
    GEO_TYPES_COLLECTION_BUSINESSES = "GEO_TYPES_COLLECTION_BUSINESSES"
    GEO_TYPES_COLLECTION_POTENTIALLY_SENSITIVE = "GEO_TYPES_COLLECTION_POTENTIALLY_SENSITIVE"
    GEO_TYPE = "GEO_TYPE"
    GEO_TYPES_COLLECTION_SMALL_POLITICALS = "GEO_TYPES_COLLECTION_SMALL_POLITICALS"
    ADDED_DURING_GEO_ENTITIES_PROMOTION = "ADDED_DURING_GEO_ENTITIES_PROMOTION"
    DENORM_LOCATION_TO_CONTAINING_COUNTRY = "DENORM_LOCATION_TO_CONTAINING_COUNTRY"
    DENORM_LOCATION_TO_CONTAINING_REGION = "DENORM_LOCATION_TO_CONTAINING_REGION"
    DENORM_LOCATION_TO_CONTAINING_CITY = "DENORM_LOCATION_TO_CONTAINING_CITY"
    MOVIE = "MOVIE"
    TV_SHOW = "TV_SHOW"
    SPORT_TEAM = "SPORT_TEAM"
    SPORT_LEAGUE = "SPORT_LEAGUE"
    ELECTIONS_ANNOTATION_PRE_RULES = "ELECTIONS_ANNOTATION_PRE_RULES"
    HAS_A_VOTING_MID = "HAS_A_VOTING_MID"
    GEO_LEGOS_TEST_SET_V2POLITICAL = "GEO_LEGOS_TEST_SET_V2_POLITICAL"
    GEO_LEGOS_TEST_SET_V2TRAVEL_DESTINATIONS = "GEO_LEGOS_TEST_SET_V2_TRAVEL_DESTINATIONS"
    GEO_LEGOS_TEST_SET_V2DINING = "GEO_LEGOS_TEST_SET_V2_DINING"
    GEO_LEGOS_TEST_SET_V2HOTEL = "GEO_LEGOS_TEST_SET_V2_HOTEL"
    TRAVEL_INTEREST = "TRAVEL_INTEREST"

    def visit(
        self,
        unknown_context_type: typing.Callable[[], T_Result],
        music_recording_cluster: typing.Callable[[], T_Result],
        music_exact_recording: typing.Callable[[], T_Result],
        music_primary_recording: typing.Callable[[], T_Result],
        music_recording_artist: typing.Callable[[], T_Result],
        music_featured_artist: typing.Callable[[], T_Result],
        music_generated_remix_artist: typing.Callable[[], T_Result],
        music_composition: typing.Callable[[], T_Result],
        music_original_artist_of_cover: typing.Callable[[], T_Result],
        music_original_recording_cluster_of_cover: typing.Callable[[], T_Result],
        music_official_video: typing.Callable[[], T_Result],
        music_official_audio: typing.Callable[[], T_Result],
        music_official_exact_recording_without_cluster: typing.Callable[[], T_Result],
        music_lyrics_video: typing.Callable[[], T_Result],
        music_live_recording: typing.Callable[[], T_Result],
        music_remix_recording: typing.Callable[[], T_Result],
        music_karaoke_version: typing.Callable[[], T_Result],
        music_instrumental_recording: typing.Callable[[], T_Result],
        music_remix_artist: typing.Callable[[], T_Result],
        music_bollywood_actor: typing.Callable[[], T_Result],
        music_ugc_song: typing.Callable[[], T_Result],
        music_art_track_or_premium_claim: typing.Callable[[], T_Result],
        short_video_background_music: typing.Callable[[], T_Result],
        short_video_background_music_composition: typing.Callable[[], T_Result],
        short_video_background_music_exact_recording: typing.Callable[[], T_Result],
        music_bass_top_level_genre: typing.Callable[[], T_Result],
        music_bass_subgenre: typing.Callable[[], T_Result],
        creator_official_channel: typing.Callable[[], T_Result],
        creator_vevo_single_channel: typing.Callable[[], T_Result],
        creator_other_single_channel: typing.Callable[[], T_Result],
        creator_multiple_channel: typing.Callable[[], T_Result],
        tv_show_footage: typing.Callable[[], T_Result],
        tv_show_genre: typing.Callable[[], T_Result],
        movie_genre: typing.Callable[[], T_Result],
        gaming_top_video_game: typing.Callable[[], T_Result],
        gaming_is_item_equipped_by: typing.Callable[[], T_Result],
        gaming_is_item_used_by: typing.Callable[[], T_Result],
        gaming_is_allied_character_of: typing.Callable[[], T_Result],
        gaming_is_character_controlled_by: typing.Callable[[], T_Result],
        legos_override_live_sports: typing.Callable[[], T_Result],
        kg_social_media_profile: typing.Callable[[], T_Result],
        person_creator: typing.Callable[[], T_Result],
        premium_tvod_movie: typing.Callable[[], T_Result],
        premium_avod_movie: typing.Callable[[], T_Result],
        premium_tvod_show: typing.Callable[[], T_Result],
        premium_movie_actor: typing.Callable[[], T_Result],
        premium_movie_director: typing.Callable[[], T_Result],
        premium_movie_genre: typing.Callable[[], T_Result],
        public_figure_uploader: typing.Callable[[], T_Result],
        public_figure_about: typing.Callable[[], T_Result],
        responsibility_clarification_needed: typing.Callable[[], T_Result],
        clarify_tfx_model: typing.Callable[[], T_Result],
        denorm_video_game_to_video_game_genres: typing.Callable[[], T_Result],
        denorm_video_game_to_video_game_series: typing.Callable[[], T_Result],
        denorm_product_line_to_brand: typing.Callable[[], T_Result],
        denorm_organization_to_brand: typing.Callable[[], T_Result],
        denorm_podcast_series_to_podcast: typing.Callable[[], T_Result],
        denorm_covid_vaccine: typing.Callable[[], T_Result],
        denorm_product_to_dominant_product_category: typing.Callable[[], T_Result],
        denorm_product_to_product_category: typing.Callable[[], T_Result],
        denormalizations: typing.Callable[[], T_Result],
        shopping_product: typing.Callable[[], T_Result],
        shopping_product_line: typing.Callable[[], T_Result],
        shopping_brand: typing.Callable[[], T_Result],
        shopping_category: typing.Callable[[], T_Result],
        creator_shopping_product: typing.Callable[[], T_Result],
        vsu_shopping_product: typing.Callable[[], T_Result],
        geo_type_restaurant_or_cafe: typing.Callable[[], T_Result],
        geo_type_establishment_poi: typing.Callable[[], T_Result],
        geo_types_collection_travel_and_tourism: typing.Callable[[], T_Result],
        geo_type_entertainment_and_recreation: typing.Callable[[], T_Result],
        geo_types_collection_businesses: typing.Callable[[], T_Result],
        geo_types_collection_potentially_sensitive: typing.Callable[[], T_Result],
        geo_type: typing.Callable[[], T_Result],
        geo_types_collection_small_politicals: typing.Callable[[], T_Result],
        added_during_geo_entities_promotion: typing.Callable[[], T_Result],
        denorm_location_to_containing_country: typing.Callable[[], T_Result],
        denorm_location_to_containing_region: typing.Callable[[], T_Result],
        denorm_location_to_containing_city: typing.Callable[[], T_Result],
        movie: typing.Callable[[], T_Result],
        tv_show: typing.Callable[[], T_Result],
        sport_team: typing.Callable[[], T_Result],
        sport_league: typing.Callable[[], T_Result],
        elections_annotation_pre_rules: typing.Callable[[], T_Result],
        has_a_voting_mid: typing.Callable[[], T_Result],
        geo_legos_test_set_v2political: typing.Callable[[], T_Result],
        geo_legos_test_set_v2travel_destinations: typing.Callable[[], T_Result],
        geo_legos_test_set_v2dining: typing.Callable[[], T_Result],
        geo_legos_test_set_v2hotel: typing.Callable[[], T_Result],
        travel_interest: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.UNKNOWN_CONTEXT_TYPE:
            return unknown_context_type()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_RECORDING_CLUSTER:
            return music_recording_cluster()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_EXACT_RECORDING:
            return music_exact_recording()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_PRIMARY_RECORDING:
            return music_primary_recording()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_RECORDING_ARTIST:
            return music_recording_artist()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_FEATURED_ARTIST:
            return music_featured_artist()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_GENERATED_REMIX_ARTIST:
            return music_generated_remix_artist()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_COMPOSITION:
            return music_composition()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_ORIGINAL_ARTIST_OF_COVER:
            return music_original_artist_of_cover()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_ORIGINAL_RECORDING_CLUSTER_OF_COVER:
            return music_original_recording_cluster_of_cover()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_OFFICIAL_VIDEO:
            return music_official_video()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_OFFICIAL_AUDIO:
            return music_official_audio()
        if (
            self
            is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_OFFICIAL_EXACT_RECORDING_WITHOUT_CLUSTER
        ):
            return music_official_exact_recording_without_cluster()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_LYRICS_VIDEO:
            return music_lyrics_video()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_LIVE_RECORDING:
            return music_live_recording()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_REMIX_RECORDING:
            return music_remix_recording()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_KARAOKE_VERSION:
            return music_karaoke_version()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_INSTRUMENTAL_RECORDING:
            return music_instrumental_recording()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_REMIX_ARTIST:
            return music_remix_artist()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_BOLLYWOOD_ACTOR:
            return music_bollywood_actor()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_UGC_SONG:
            return music_ugc_song()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_ART_TRACK_OR_PREMIUM_CLAIM:
            return music_art_track_or_premium_claim()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SHORT_VIDEO_BACKGROUND_MUSIC:
            return short_video_background_music()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SHORT_VIDEO_BACKGROUND_MUSIC_COMPOSITION:
            return short_video_background_music_composition()
        if (
            self
            is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SHORT_VIDEO_BACKGROUND_MUSIC_EXACT_RECORDING
        ):
            return short_video_background_music_exact_recording()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_BASS_TOP_LEVEL_GENRE:
            return music_bass_top_level_genre()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MUSIC_BASS_SUBGENRE:
            return music_bass_subgenre()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.CREATOR_OFFICIAL_CHANNEL:
            return creator_official_channel()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.CREATOR_VEVO_SINGLE_CHANNEL:
            return creator_vevo_single_channel()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.CREATOR_OTHER_SINGLE_CHANNEL:
            return creator_other_single_channel()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.CREATOR_MULTIPLE_CHANNEL:
            return creator_multiple_channel()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.TV_SHOW_FOOTAGE:
            return tv_show_footage()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.TV_SHOW_GENRE:
            return tv_show_genre()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MOVIE_GENRE:
            return movie_genre()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GAMING_TOP_VIDEO_GAME:
            return gaming_top_video_game()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GAMING_IS_ITEM_EQUIPPED_BY:
            return gaming_is_item_equipped_by()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GAMING_IS_ITEM_USED_BY:
            return gaming_is_item_used_by()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GAMING_IS_ALLIED_CHARACTER_OF:
            return gaming_is_allied_character_of()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GAMING_IS_CHARACTER_CONTROLLED_BY:
            return gaming_is_character_controlled_by()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.LEGOS_OVERRIDE_LIVE_SPORTS:
            return legos_override_live_sports()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.KG_SOCIAL_MEDIA_PROFILE:
            return kg_social_media_profile()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PERSON_CREATOR:
            return person_creator()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PREMIUM_TVOD_MOVIE:
            return premium_tvod_movie()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PREMIUM_AVOD_MOVIE:
            return premium_avod_movie()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PREMIUM_TVOD_SHOW:
            return premium_tvod_show()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PREMIUM_MOVIE_ACTOR:
            return premium_movie_actor()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PREMIUM_MOVIE_DIRECTOR:
            return premium_movie_director()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PREMIUM_MOVIE_GENRE:
            return premium_movie_genre()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PUBLIC_FIGURE_UPLOADER:
            return public_figure_uploader()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.PUBLIC_FIGURE_ABOUT:
            return public_figure_about()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.RESPONSIBILITY_CLARIFICATION_NEEDED:
            return responsibility_clarification_needed()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.CLARIFY_TFX_MODEL:
            return clarify_tfx_model()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_VIDEO_GAME_TO_VIDEO_GAME_GENRES:
            return denorm_video_game_to_video_game_genres()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_VIDEO_GAME_TO_VIDEO_GAME_SERIES:
            return denorm_video_game_to_video_game_series()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_PRODUCT_LINE_TO_BRAND:
            return denorm_product_line_to_brand()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_ORGANIZATION_TO_BRAND:
            return denorm_organization_to_brand()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_PODCAST_SERIES_TO_PODCAST:
            return denorm_podcast_series_to_podcast()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_COVID_VACCINE:
            return denorm_covid_vaccine()
        if (
            self
            is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_PRODUCT_TO_DOMINANT_PRODUCT_CATEGORY
        ):
            return denorm_product_to_dominant_product_category()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_PRODUCT_TO_PRODUCT_CATEGORY:
            return denorm_product_to_product_category()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORMALIZATIONS:
            return denormalizations()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SHOPPING_PRODUCT:
            return shopping_product()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SHOPPING_PRODUCT_LINE:
            return shopping_product_line()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SHOPPING_BRAND:
            return shopping_brand()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SHOPPING_CATEGORY:
            return shopping_category()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.CREATOR_SHOPPING_PRODUCT:
            return creator_shopping_product()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.VSU_SHOPPING_PRODUCT:
            return vsu_shopping_product()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_TYPE_RESTAURANT_OR_CAFE:
            return geo_type_restaurant_or_cafe()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_TYPE_ESTABLISHMENT_POI:
            return geo_type_establishment_poi()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_TYPES_COLLECTION_TRAVEL_AND_TOURISM:
            return geo_types_collection_travel_and_tourism()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_TYPE_ENTERTAINMENT_AND_RECREATION:
            return geo_type_entertainment_and_recreation()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_TYPES_COLLECTION_BUSINESSES:
            return geo_types_collection_businesses()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_TYPES_COLLECTION_POTENTIALLY_SENSITIVE:
            return geo_types_collection_potentially_sensitive()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_TYPE:
            return geo_type()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_TYPES_COLLECTION_SMALL_POLITICALS:
            return geo_types_collection_small_politicals()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.ADDED_DURING_GEO_ENTITIES_PROMOTION:
            return added_during_geo_entities_promotion()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_LOCATION_TO_CONTAINING_COUNTRY:
            return denorm_location_to_containing_country()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_LOCATION_TO_CONTAINING_REGION:
            return denorm_location_to_containing_region()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.DENORM_LOCATION_TO_CONTAINING_CITY:
            return denorm_location_to_containing_city()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.MOVIE:
            return movie()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.TV_SHOW:
            return tv_show()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SPORT_TEAM:
            return sport_team()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.SPORT_LEAGUE:
            return sport_league()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.ELECTIONS_ANNOTATION_PRE_RULES:
            return elections_annotation_pre_rules()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.HAS_A_VOTING_MID:
            return has_a_voting_mid()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_LEGOS_TEST_SET_V2POLITICAL:
            return geo_legos_test_set_v2political()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_LEGOS_TEST_SET_V2TRAVEL_DESTINATIONS:
            return geo_legos_test_set_v2travel_destinations()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_LEGOS_TEST_SET_V2DINING:
            return geo_legos_test_set_v2dining()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.GEO_LEGOS_TEST_SET_V2HOTEL:
            return geo_legos_test_set_v2hotel()
        if self is YoutubeDiscoveryLegosLegosSemanticRelationshipContextType.TRAVEL_INTEREST:
            return travel_interest()
