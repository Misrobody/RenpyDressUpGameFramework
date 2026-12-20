
from renpy.store import show_screen, Hide
import renpy

"""renpy
init python:
"""

import datetime, os

class DollExporter:
    
    @staticmethod
    def _show_message(message):
        renpy.show_screen(
            "confirm",
            message=message,
            yes_action=Hide("confirm"),
            no_action=Hide("confirm"),
            no_show=False,
            yes_message="Got it!"
        )    
        
    @staticmethod
    def save(doll, width, height):
        if renpy.emscripten:
            DollExporter.save_web()
        else:
            DollExporter.save_doll_desktop(doll, width, height)    
        
    @staticmethod
    def save_doll_web():
        """
        Web builds cannot save rendered files directly.
        Displays an informational message instructing the player
        to use screenshots instead.
        """
        DollExporter._show_message(
            "The save function is only available on desktop for technical reasons. However, fell free to take a screenshot of your character!"
        )

    @staticmethod
    def save_doll_desktop(doll, width, height): 
        """
        Renders the current doll composite to a JPG file and saves
        it to the game directory.          
        Output filename format: <game_name><timestamp>.jpg
        """            
        filename = (
            f"{renpy.config.name}"
            f"{datetime.datetime.now():%Y%m%d%H%M%S}.jpg"
        )
        renpy.render_to_file(doll, filename, width, height)
        full_path = os.path.join(config.basedir, filename)         
        DollExporter._show_message(
            f"Your Character has been saved at:\n"
            f"{{color={gui.muted_color}}}{full_path}"
        )
        
    