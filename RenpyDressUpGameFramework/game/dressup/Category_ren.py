from renpy.store import Transform, Solid, At, Crop

"""renpy
init python:
"""

class Category:
    """
    Defines a customizable doll layer and its available assets.

    Stores category metadata, default configuration, and asset references.
    Provides image generation utilities using externally supplied color state.

    Does not maintain individual doll selections or colors.
    
    Asset folders are expected to follow the format:
        <priority> - <group> - <category>
    """
       
    def __init__(
        self, category_group, name, priority,
        doll_data, imgset_path, category_data,
        base_index=-1      
    ):
        """
        Create a category from an asset folder definition.
        Args:
            category_group: Parent CategoryGroup object.
            name:           Internal category identifier.
            priority:       Layer render priority. Higher values render above lower ones.
            base_index:     Default equipped item on initialization.
        """
        self.doll_data = doll_data
        self.imgset_path = imgset_path
        self.category_data = category_data
        
        self._empty_image = Transform(
            Solid("#00000000"),
            xysize=(self.doll_data.width, self.doll_data.height)
        )
              
        self._category_group = category_group
        self._name = name.title().replace("_", " ")
        self.key = name
        self._priority = priority      
        self._base_index = base_index         
        self._manager_key = "DEFAULT_MANAGER"
              
        self._asset_path = f"{self._priority} - {self.category_group.key} - {self.key}"
        self._item_count = self.doll_data.count_list[self._asset_path]

    def __repr__(self):
        return self._name

    @property
    def priority(self):
        return self._priority

    @property
    def base_index(self):
        return self._base_index

    @property
    def category_group(self):
        return self._category_group

    @property
    def item_count(self):
        return self._item_count

    @property
    def manager_key(self):
        return self._manager_key

    @property
    def name(self):
        return self._name

    def get_image(self, index, color_manager):
        if index == -1:
            return self._empty_image

        return At(
            f"{self.imgset_path}/{self._asset_path}/{self.key}_{index}.PNG",
            color_manager.get_rgb_transform()
        )   
        
    def get_button_image(self, index, item_size, color_manager):
        """
        Generates a cropped preview image used by wardrobe buttons.
        Crop data is retrieved from CROP_LIST and automatically scaled
        to fit the preview area.
        """
        item_key = f"{self.key}_{index}.PNG"
        keys_test = self.doll_data.crop_list.keys()
        assert item_key in keys_test, f"{item_key} is not in crop_list.keys():\n{keys_test}"
            
        # Expand the detected crop region to provide a more usable
        # thumbnail area around the item.
        mean_x, mean_y, dev_x, dev_y = self.doll_data.crop_list[item_key]

        CROP_PADDING_FACTOR = 1.2
        dev_x = round(min(CROP_PADDING_FACTOR*max(dev_x, 1), self.doll_data.width))
        dev_y = round(min(CROP_PADDING_FACTOR*max(dev_y, 1), self.doll_data.height))

        x0 = max(int(mean_x - dev_x/2), 0)
        y0 = max(int(mean_y - dev_y/2), 0)
        
        scalef = min(item_size / dev_x, item_size / dev_y)
        return  Transform(
            Crop((x0, y0, dev_x, dev_y),
            self.get_image(index, color_manager)),
            zoom=scalef
        )

    # Setters

    def set_base_index(self, i):
        self._base_index = i

    def set_manager_key(self, key):
        self._manager_key = key



