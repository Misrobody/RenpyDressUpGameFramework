################################################################################
# Doll Data Loading
#
# Loads all the doll metadata from doll_data.json and doll_category_data.
#
# The doll_data.json file contains:
# - doll_width : Width of the complete doll sprite sheet.
# - doll_height : Height of the complete doll sprite sheet.
# - crop_list : Layer crop coordinates used when extracting assets.
# - count_list : Number of available variants for each layer/category.
# This file is not meant to be edited by the user.

# The doll_category_data file contains:
# - channels : defines the order in which the red, green, blue and gray
#   channels are interpreted. The fixed framework mapping is:
#       * unmutable color.
#       * mutable color 1.
#       * mutable color 2.
#       * mutable color 3.
# - skin_layer : the category key containing the skin.
# - default_category : the default selected category key.
# - default_group : the default selected category group.
# - category_config : the config details for each category.
#   A category key has two suppliable parameters:
#       * base_index : if provided, the index of the preselected item.
#       * manager : the color manager used by the category.
#         Please see the ColorManager.rpy file for more details.
#
# Data is loaded at init priority -100 so it is available before any
# image generation, layer setup, or wardrobe screens are initialized.
#
################################################################################

init -100 python:
    import json
    import builtins

    ################################################################################
    # JSON Loading
    ################################################################################

    def load_json(filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    ################################################################################
    # Generic Validation
    ################################################################################

    def validate_data(required_fields, data, cls):
        for field in required_fields:
            if field not in data:
                raise ValueError(
                    f"Missing required field: {field}"
                )
        if cls == DollData:
            validate_doll_data(data)
        elif cls == DollCategoryData:
            validate_doll_category_data(data)

    ################################################################################
    # Doll Data Validation
    ################################################################################

    def validate_doll_data(data):
        assert isinstance(data["doll_width"], int), \
            f"doll_width must be an int, got {type(data['doll_width']).__name__}"
            
        assert data["doll_width"] > 0, \
            f"doll_width must be > 0, got {data['doll_width']}"
            
        assert isinstance(data["doll_height"], int), \
            f"doll_height must be an int, got {type(data['doll_height']).__name__}"
            
        assert data["doll_height"] > 0, \
            f"doll_height must be > 0, got {data['doll_height']}"
            
        assert isinstance(data["crop_list"], builtins.dict), \
            f"crop_list must be a dict, got {type(data['crop_list']).__name__}"
            
        assert isinstance(data["count_list"], builtins.dict), \
            f"count_list must be a dict, got {type(data['count_list']).__name__}"
            
        for key, value in data["crop_list"].items():
            assert isinstance(key, str), \
                f"crop_list key must be a str, got {type(key).__name__}"
                
            assert isinstance(value, (builtins.list, builtins.tuple)), \
                f"crop_list['{key}'] must be a list or tuple, got {type(value).__name__}"
                
            assert len(value) == 4, \
                f"crop_list['{key}'] must contain exactly 4 values, got {len(value)}"
                
            assert all(isinstance(v, int) for v in value), \
                f"crop_list['{key}'] must contain only integers"
                
        for key, value in data["count_list"].items():
            assert isinstance(key, str), \
                f"count_list key must be a str, got {type(key).__name__}"
                
            assert isinstance(value, int), \
                f"count_list['{key}'] must be an int, got {type(value).__name__}"

    def validate_doll_category_data(data):
        expected_channels = {"gray", "green", "blue", "red"}
        assert isinstance(data["channels"], builtins.list), \
            f"channels must be a list, got {type(data['channels']).__name__}"
          
        assert len(data["channels"]) == 4, \
            f"channels must contain exactly 4 values, got {len(data['channels'])}"
            
        assert set(data["channels"]) == expected_channels, \
            f"channels must contain exactly {sorted(expected_channels)}, got {data['channels']}"
            
        for field in ("skin_layer", "default_category", "default_group"):
            assert isinstance(data[field], str), \
                f"{field} must be a str, got {type(data[field]).__name__}"
     
    ################################################################################
    # Data Construction
    ################################################################################

    def build_data(filepath, required_fields, cls):
        data = load_json(filepath)
        validate_data(required_fields, data, cls)

        return cls(
            *(data[field] for field in required_fields)
        )

    def load_doll_data(filepath):
        return build_data(
            filepath,
            [
                "doll_width",
                "doll_height",
                "crop_list",
                "count_list"
            ],
            DollData
        )
            
    def load_doll_category_data(filepath):
        return build_data(
            filepath,
            [
                "channels",
                "skin_layer",
                "default_category",
                "default_group",
                "category_config"
            ],
            DollCategoryData
        )

    ################################################################################
    # Framework Initialization
    ################################################################################
        
    DOLL_DATA = load_doll_data(
        renpy.loader.transfn(f"{IMAGESET_PATH}/doll_data.json")
    )

    DOLL_CATEGORY_DATA = load_doll_category_data(
        renpy.loader.transfn(f"{IMAGESET_PATH}/doll_category_data.json")
    )  

