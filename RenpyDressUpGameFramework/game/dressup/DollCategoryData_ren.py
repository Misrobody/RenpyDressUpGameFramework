"""renpy
init -500 python:
"""

class DollCategoryData:
    '''
    Contains all the doll parameters that can be modified by the user.
    '''
    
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

    