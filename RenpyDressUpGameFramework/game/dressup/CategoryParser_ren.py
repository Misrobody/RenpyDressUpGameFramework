import renpy
from CategoryGroup_ren import CategoryGroup
from Category_ren import Category

"""renpy
init python:
"""

import os
from collections import defaultdict

class CategoryParser:
    
    @staticmethod
    def read_cats(imageset_path, doll_data, category_data):
        '''
        Reads the doll folder structure and generates runtime category objects.
        Expected folder format: <priority> - <group> - <category>
        Returns:
            subs -> group lookup table
            cats -> category lookup table
            maps -> group -> category mapping
            '''
        cats = {}
        subs = {}
        maps = defaultdict(list)
        imgset_name = imageset_path.split("/")[-1]
        for root, dirs, files in os.walk(os.path.join(renpy.config.gamedir, "images", imgset_name)):
            for dirname in dirs:
                infos = dirname.split(" - ")
                if infos[1] not in subs:
                    subs[infos[1]] = CategoryGroup(infos[1], priority=len(subs))
                curcat = Category(
                    subs[infos[1]], 
                    infos[2], 
                    int(infos[0]),
                    doll_data,
                    imageset_path,
                    category_data
                )
                cats[infos[2]] = curcat
                maps[curcat.category_group.key].append(curcat)
        return subs, cats, maps