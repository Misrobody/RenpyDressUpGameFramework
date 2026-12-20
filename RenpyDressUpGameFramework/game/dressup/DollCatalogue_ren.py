################################################################################
# Catalogue System
#
# Scans the doll asset directory and automatically builds:
# - Category Groups (body, face, clothing, etc.)
# - Categories (hair, eyes, mouth, skin, etc.)
# - Group -> Category mappings
#
# The catalogue acts as the central controller for:
# - Item selection
# - Category navigation
# - Color management
# - Character composition 
# - Saving rendered dolls
################################################################################

from store import CategoryParser
from store import build_manager_catalogue

"""renpy
init python:
"""

################################################################################
# Catalogue
################################################################################

class DollCatalogue:
    '''
    Defines the available customization options for a doll.

    Stores category definitions, asset references, and default configurations
    without maintaining the mutable state of individual dolls.
    '''
    
    def __init__(self, category_data, doll_data, imgset_path):
        self._doll_data = doll_data
        self._category_data = category_data # Category configuration
        self._imgset_path = imgset_path # Asset directory
        self._groups = None # Available category groups
        self._categories = None # Available category definitions
        self._mappings = None # Group-to-category relationships
        self._layer_order = None # Rendering order
        
        # Available color manager configurations
        self.manager_catalogue = build_manager_catalogue(
            category_data.channels
        )       
        self._initialize_categories()

    def get_category(self, key):
        return self._categories[key]

    @property
    def group_keys(self):
        return self._mappings.keys()
    
    @property
    def layer_order(self):
        return self._layer_order

    def _initialize_categories(self): 
        """
        Initializes all catalogue data.
        
        Steps:
        1. Load category definitions from disk.
        2. Build layer render order.
        3. Sort categories by priority.
        4. Apply category-specific defaults.
        5. Attach configured ColorManagers.
        """   
        self._groups, self._categories, self._mappings = CategoryParser.read_cats(self._imgset_path, self._doll_data, self._category_data)

        self._layer_order = sorted(
            self._categories.keys(),
            key=lambda k: self._categories[k]._priority,
            reverse=True
        )

        for i in self._mappings.keys():
            self._mappings[i] = sorted(
                self._mappings[i],
                 key=lambda c: self._categories[c.key]._priority,
                reverse=True
            )

        for key, config in self._category_data.category_config.items():
            category = self._categories[key]
            if "base_index" in config:
                category.set_base_index(config["base_index"])
            if "manager" in config:
                mgr = config["manager"]
                if mgr:
                    category.set_manager_key(mgr)
    


            
        