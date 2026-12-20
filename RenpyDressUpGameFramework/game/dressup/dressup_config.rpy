## This file contains all the adjustable parameters of the framework

################################################################################
## Initialization
################################################################################

init -320 python:  
    # The path to the base directory of the doll imageset. Do not put trailing /
    IMAGESET_PATH = "images/doll" 
    # or "images/doll_2" to try out the other included example

    DOLL_DATA = DollDataLoader.load_doll_data(
        renpy.loader.transfn(f"{IMAGESET_PATH}/doll_data.json")
    )

    DOLL_CATEGORY_DATA = DollDataLoader.load_doll_category_data(
        renpy.loader.transfn(f"{IMAGESET_PATH}/doll_category_data.json")
    )  

################################################################################
## UI Constants
################################################################################

## Globals #####################################################################

## The backend through which all the doll components are fetched.
define catalogue = DollCatalogue(DOLL_CATEGORY_DATA, DOLL_DATA, IMAGESET_PATH)
define doll = Doll(catalogue)

## The width of the available space besides the doll.
define dressup.control_panel_width = config.screen_width - DOLL_DATA.width

## The global outline color for all the UI elements with "dynamic" outlines.
define dressup.outline_color = "#999999"


## Control Panel ###############################################################

define dressup.control_panel.padding = 20


## Item Grid ###################################################################

## The number of columns of the item grid.
define dressup.grid.columns = 6

## The number of rows of the item grid.
define dressup.grid.rows = max(
    (doll.current_stock() + 4) // dressup.grid.columns, 3
)

## The spacing between the items of the item grid.
define dressup.grid.spacing = 15

## The alignment of the item grid.
define dressup.grid.align = (.5, .5)

define dressup.grid.item_padding = 5

define dressup.grid.width = dressup.control_panel_width - dressup.control_panel.padding * 2 -100

## The size of each item display box of the item grid.
define dressup.grid.item_size = distribute_width(
                                    dressup.grid.width,
                                    dressup.grid.columns,
                                    dressup.grid.spacing,
                                    dressup.grid.item_padding
                                )

## The width and height of the item grid.
define dressup.grid.height = 3 * dressup.grid.item_size + 2 * dressup.grid.spacing + 2 * dressup.grid.item_padding * 4


### Group Buttons ##############################################################

## The spacing between the buttons.
define dressup.gbuttons.spacing = -5

## The alignment of the button bar.
define dressup.gbuttons.align = (.5, .5)

## The text size of the buttons.
define dressup.gbuttons.text_size = gui.interface_text_size - 1/8 * gui.interface_text_size

## The text alignment within the buttons.
define dressup.gbuttons.text_align = (.5, .5)

## The width and height of the buttons.
define dressup.gbuttons.button_width = distribute_width(int(0.75*dressup.control_panel_width), len(catalogue.group_keys), dressup.gbuttons.spacing)
define dressup.gbuttons.button_height = 48

## The default color of the buttons.
define dressup.cbar.group_color = "#c2c2c2"

## The color displayed when a given button is selected.
define dressup.cbar.group_selected_color = "#ffffff"


## Category Buttons ############################################################

init -300 python:
    def distribute_width(total_width, count, spacing=0, padding=0):
        if count <= 0:
            return 0

        return max(0, (
            total_width
            - (count - 1) * spacing
            - 2 * count * padding
        ) // count)

## The spacing between the buttons.
define dressup.cbuttons.spacing = -5

## The alignment of the button bar.
define dressup.cbuttons.align = (0, .5)

## The text size of the buttons.
define dressup.cbuttons.text_size = gui.interface_text_size

## The text alignment within the buttons.
define dressup.cbuttons.text_align = (.5, .5)

## The width and height of the buttons.
define dressup.cbuttons.button_width = distribute_width(dressup.grid.width, len(doll.current_categories()), dressup.cbuttons.spacing)
define dressup.cbuttons.button_height = 55

## The default color of the buttons.
define dressup.cbar.category_color = dressup.cbar.group_selected_color

## The color displayed when a given button is selected.
define dressup.cbar.category_selected_color =  "#ffd932"


## Color Menu ##################################################################

## The width and height of the color selection panel, otherwise known as the color menu.
define dressup.cmenu.width = 718
define dressup.cmenu.height = 200


## Color Menu Toggle ###########################################################

## The width and height of the area spanned by the color selection mode buttons.
define dressup.cmenu.toggle.width = 190
define dressup.cmenu.toggle.height = int(0.75 * dressup.cmenu.height)//2


## Color Buttons ###############################################################

## The width and height of the buttons that allow color switching.
define dressup.cmenu.cbutton.width = 230
define dressup.cmenu.cbutton.height = 70

## The spacing between these buttons.
define dressup.cmenu.cbutton.spacing = -5


## Color Swatch ################################################################

## The outline width of the big color preview.
define dressup.cmenu.swatch.outline_width = 4

## The width and height of the big color preview.
define dressup.cmenu.swatch.width = 100
define dressup.cmenu.swatch.height = 150


## Color List ##################################################################

## The width of the little color selector buttons for the color list widget.
define dressup.cmenu.clist.button_width = 60

## The number of rows and columns.
define dressup.cmenu.clist.rows = 3
define dressup.cmenu.clist.columns = 7

## The spacing between the grid items.
define dressup.cmenu.clist.spacing = 0

## The outline width of the individual items.
define dressup.cmenu.clist.outline_width = 4


## Color Picker ################################################################

init -200 python:
    ## The color picker width
    dressup.cmenu.cpicker.width = 550

    ## The color picker height
    dressup.cmenu.cpicker.height = 115

## The spacing between the color picker and the hue selection bar.
define dressup.cmenu.cpicker.spacing = 5