init -310 python:
    class DollData:
        def __init__(self, width, height, crop_list, count_list):
            self.width = width
            self.height = height
            self.crop_list = crop_list
            self.count_list = count_list

    class DollCategoryData:
        def __init__(
            self, 
            channels, 
            skin_layer, 
            default_category, 
            default_group, 
            category_config
        ):
            self.channels = channels
            self.skin_layer = skin_layer
            self.default_category = default_category
            self.default_group = default_group
            self.category_config = category_config

        