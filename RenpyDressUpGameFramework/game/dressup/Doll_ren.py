
import renpy
from renpy.store import Transform, Composite, DynamicDisplayable
from DollExporter_ren import DollExporter

"""renpy
init python:
"""

import copy

class Doll:
    """
    Represents an individual doll based on a DollCatalogue.

    Maintains its own item selections and color configurations,
    independently of other dolls sharing the same catalogue.
    Handles customization, rendering, and exporting.
    """
    
    def __init__(self, catalogue):
        self.catalogue = catalogue # Reference to available customization options
        self.data = catalogue._doll_data # Doll metadata, including dimensions

        # Currently selected editing category
        self._current_category_key = catalogue._category_data.default_category
        
        # Currently selected editing group
        self._current_group_key = catalogue._category_data.default_group   
             
        # Currently selected item per category
        self._selections = {
            key: category.base_index
            for key, category in catalogue._categories.items()
        }
        
        # Color state for each category
        self._color_managers = {
            key: copy.deepcopy(catalogue.manager_catalogue[category.manager_key])
            for key, category in catalogue._categories.items()
        }
   
    def select(self, index):
        self._selections[self._current_category_key] = index
   
    def deselect(self):       
        key = self._current_category_key
        category = self.catalogue._categories[key]
        self._selections[key] = category.base_index
   
    def toggle_item(self, item_id):
        if self.current_item == item_id:
            self.deselect()
        else:
            self.select(item_id)
       
    def reset_all_selections(self):
        for key, category in self.catalogue._categories.items():
            self._selections[key] = category.base_index
            self._color_managers[key].reset_colors()
    
    def random_outfit(self):
        for key, category in self.catalogue._categories.items():
            self._selections[key] = renpy.random.randint(
                category.base_index,
                category.item_count - 1
            )           
            self._color_managers[key].random_colors()
    
    # Setters
    
    def set_current_category(self, key):
        self._current_category_key = key
        self._color_managers[key].update_pickers()

    def set_current_group(self, key):
        self._current_group_key = key
        self._current_category_key = self.catalogue._mappings[key][0].key
   
    def set_current_color(self, color, index=0):
        manager = self.current_color_manager

        channels = [
            ch for ch in manager.channels
            if manager._active_channels[ch]
        ]

        manager.set_color(color, channels[index])
               
    def is_selected_subcategory(self, cur):
            return self._current_category_key == cur
        
    # Getters

    @property
    def current_color_manager(self):
        return self._color_managers[self._current_category_key]

    @property
    def current_category_key(self):
        return self._current_category_key

    @property
    def current_group_key(self):
        return self._current_group_key

    @property
    def current_category(self):
        return self.catalogue._categories[self._current_category_key]
 
    @property
    def current_item(self):
        return self._selections[self._current_category_key]
       
    def current_categories(self):
        return sorted(
                self.catalogue._mappings[self._current_group_key],
                key=lambda k: self.catalogue._categories[k.key]._priority,
                reverse=True
            )
    
    def current_stock(self):
        return self.current_category.item_count
       
    def get_button(self, item_id, item_size):
        return self.current_category.get_button_image(
            item_id,
            item_size,
            self.current_color_manager
        )
      
    def get_doll(self, dynamic = False):
        """
        Builds the final layered character image. If `dynamic` is True,
        return a DynamicDisplayable that updates over time;
        otherwise return a static Transform.
        Layers are composited according to _layer_order.
        """
        def build_composite():
            return Transform(Composite(
                (self.data.width, self.data.height),
                *[
                    coord
                    for key in self.catalogue._layer_order
                    #for coord in ((0, 0), self.catalogue._categories[key].current_image)
                    for coord in ((0, 0), self.catalogue._categories[key].get_image(self._selections[key], self._color_managers[key]))
                ]
            ))

        if dynamic:
            def doll_callback(st, at):
                return build_composite(), 0.05
            return DynamicDisplayable(doll_callback)
        else:
            return build_composite()

    def save_doll(self):
        """
        Saves the currently assembled character.
        """
        DollExporter.save(
            self.get_doll(),
            self.data.width,
            self.data.height
        )