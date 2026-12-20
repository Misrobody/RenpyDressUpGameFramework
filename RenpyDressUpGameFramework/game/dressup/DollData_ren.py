"""renpy
init -500 python:
"""

class DollData:
    '''
    All the automatically generated data from a given imgset (includes precomputed stuff)
    '''
    
    def __init__(self, width, height, crop_list, count_list):
        self.width = width
        self.height = height
        self.crop_list = crop_list
        self.count_list = count_list