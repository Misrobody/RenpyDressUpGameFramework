################################################################################
# Dress-Up UI
#
# Main screens used by the outfit creator.
#
# Layout:
#   outfits_ui
#   ├── top_menu
#   ├── category_bar
#   ├── item_grid
#   └── color_menu
#       ├── color_menu_buttons
#       ├── color_menu_list
#       └── color_menu_picker
#
# Global state:
#   picker : bool
#       False = use palette swatches
#       True  = use free color picker
#
################################################################################

################################################################################
# Color Menu Screens
################################################################################

## State variable for color menu picker screen
## Dictates whether the color list or color picker is shown
default picker = False

## Color Menu Buttons ##########################################################
##
## Displays the available color channels for the currently selected item.
##
## Each button corresponds to a color slot managed by the active category's
## color manager. Selecting a button changes the active color channel that
## will be edited by either the palette view or free-form picker.

screen color_menu_buttons(cm):
    style_prefix "cmenu_buttons"

    vbox:
        for i in range(len(cm.get_active_color_swatches())):
            button:
                selected (cm.cur_color == i)
                action Function(cm.set_cur_color, i)

                fixed:
                    xysize (dressup.cmenu.cbutton.width, dressup.cmenu.cbutton.height)

                    add "gui_bg" at hover_effect_category:
                        xysize (dressup.cmenu.cbutton.width, dressup.cmenu.cbutton.height)

                    hbox:
                        spacing 10 xoffset 15 align (.0, .5)                      
                        add cm.get_active_color_swatches()[i]:
                            align (.5, .5)
                            xysize (
                                int(2/3 * dressup.cmenu.cbutton.height),
                                int(2/3 * dressup.cmenu.cbutton.height)
                            )
                            at outline(
                                color=dressup.outline_color,
                                width=4
                            )

                        text cm.get_active_pickers()[i].color.hexcode:
                            style "cmenu_buttons_button_text"


style test:
    color "#9b0f0f"

style toto:
    color "#ffb3b3"

style cmenu_buttons_button_text:
    align (0.5, 0.5)
    color gui.text_color
    size 30

style cmenu_buttons_vbox:
    spacing dressup.cmenu.cbutton.spacing

style cmenu_buttons_button:
    xsize dressup.cmenu.cbutton.width
    ysize dressup.cmenu.cbutton.height
    background None
    padding (0, 0, 0, 0)


## Color Menu Picker ###########################################################
##
## Displays the free-form color picker used to select arbitrary colors.
##
## Retrieves the currently active picker widget from the current category's
## color manager and displays both the picker and hue adjustment bar.
##
## Used when:
## picker == True

screen color_menu_picker(cm):
    style_prefix 'cpicker'

    $ p = cm.cur_picker()

    vbox:   
        align(.5, .5)
        xoffset 6
        spacing dressup.cmenu.cpicker.spacing                           
        add p:
            at outline(
                color=dressup.outline_color,
                width=dressup.cmenu.swatch.outline_width
            )
            xsize dressup.cmenu.cpicker.width
            ysize dressup.cmenu.cpicker.height
        bar value FieldValue(p, "hue_rotation", 1.0):
            xsize dressup.cmenu.cpicker.width
            at outline(
                color=dressup.outline_color,
                width=dressup.cmenu.swatch.outline_width
            )
            
    

## Color Menu List #############################################################
##
## Displays the predefined color palette for the currently selected color
## channel.
##
## Each swatch applies a specific color value to the active channel when
## selected.
##
## Used when:
## picker == False

screen color_menu_list(cm):
    style_prefix "clist"
    $ channel, colors = cm.cur_color_list()

    grid dressup.cmenu.clist.columns dressup.cmenu.clist.rows:
        align(.5, .5)             
        for c in colors:
            button: 
                add Solid(c) at outline(
                    color=dressup.outline_color,
                    width=dressup.cmenu.clist.outline_width
                )
                action [
                    Function(cm.set_color, c, channel) ,
                    SelectedIf(c == cm.cur_color_value())
                ]
                
                at hover_effect_color

style clist_grid:
    spacing dressup.cmenu.clist.spacing

style clist_button:
    xysize (dressup.cmenu.clist.button_width, dressup.cmenu.clist.button_width)

## Color Menu Toggle ###########################################################

screen color_menu_toggle():
    style_prefix "cmenu_toggle"
    vbox spacing -2:
        yalign .5
        button at hover_effect_groups:
            text "Color List" style "cmenu_toggle_button_text"
            action SetVariable("picker", False)   
            selected not picker
            if not picker:
                add Solid("#ffffff"):
                    xysize(10, dressup.cmenu.toggle.height -4) 
                    yoffset -4
                    xoffset -10

        button at hover_effect_groups:   
            text "Color Picker" style "cmenu_toggle_button_text"
            action SetVariable("picker", True)
            selected picker
            if picker:
                add Solid("#ffffff"):
                    xysize(10, dressup.cmenu.toggle.height -4) 
                    yoffset -4
                    xoffset -10
                  
style cmenu_toggle_button:
    background "gui_bg"
    xysize (dressup.cmenu.toggle.width, dressup.cmenu.toggle.height) 

style cmenu_toggle_button_text:
    size gui.interface_text_size - 1/8 * gui.interface_text_size
    align(.5, .5)

## Color Menu Swatch ###########################################################

screen color_menu_swatch(cm):
    add cm.cur_color_swatch():
        align(.5, .5)          
        xsize dressup.cmenu.swatch.width
        ysize dressup.cmenu.swatch.height
        at outline(
            color=dressup.outline_color,
            width=dressup.cmenu.swatch.outline_width
        )
                
## Color Menu ##################################################################
##
## Main color customization panel.
##
## Combines color channel selection, current color preview, and color editing
## controls. Depending on the current picker state, either the predefined
## color list or the free-form color picker is displayed.
##
## Displays a placeholder message when the current category does not support
## color customization.

screen color_selection(cm):
    frame:
        padding(20, 10, 20, 10)
        xsize dressup.cmenu.width
        ysize dressup.cmenu.height  
        hbox align (0.0, 0.5) spacing 15:
            use color_menu_swatch(cm)    
            if picker:
                use color_menu_picker(cm)
            else:
                use color_menu_list(cm)

screen color_menu():  
    style_prefix "cm_menu"
    $ cm = doll.current_color_manager
    if not len(cm.get_active_color_lists()):
        text "No colors" style "cmenu_menu_frame_text" 
    else:
        hbox spacing -2:          
            use color_menu_buttons(cm)     
            use color_selection(cm)
            use color_menu_toggle()

style cmenu_menu_frame:
    xsize dressup.cmenu.width
    ysize dressup.cmenu.height  

style cmenu_menu_frame_text:
    color gui.text_color
    align(.5, .5)

################################################################################
# Item Selection Screens
################################################################################


## Item Grid ###################################################################
##
## Displays all available items belonging to the currently selected category.
##
## Items are arranged in a scrollable grid. Selecting an item toggles its
## equipped state and updates the doll preview.
##
## Grid dimensions are calculated dynamically based on the number of items
## available in the current category.

screen item_grid():
    style_prefix "item_grid"
    viewport:
        mousewheel "vertical"
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"     
        grid dressup.grid.columns dressup.grid.rows:
            for i in range(0, doll.current_stock()):
                button at hover_effect_clothes:
                    padding(
                        dressup.grid.item_padding,
                        dressup.grid.item_padding,
                        dressup.grid.item_padding,
                        dressup.grid.item_padding
                    )
                    frame:
                        margin(0,0,0,0)
                        background None
                        add doll.get_button(i, dressup.grid.item_size) align(.5, .5)
                        
                    action [
                        Function(doll.toggle_item, i),
                        SelectedIf(doll.current_item == i)
                    ]                

style item_grid_viewport:
    xsize dressup.grid.width 
    ysize dressup.grid.height

style item_grid_grid:
    align dressup.grid.align
    spacing dressup.grid.spacing

style item_grid_frame:
    xysize (dressup.grid.item_size, dressup.grid.item_size)

style item_grid_button:
    background "gui_bg"                       
    xysize (
        dressup.grid.item_size + dressup.grid.item_padding * 2,
        dressup.grid.item_size + dressup.grid.item_padding * 2
    )
  
################################################################################
# Navigation Screens
################################################################################


## Category Buttons ############################################################
##
## Displays the currently selected group of item categories

screen category_buttons():
    style_prefix "cbuttons"
    hbox:      
        for v in doll.current_categories():
            button:  
                text "[v]" style "cbuttons_button_text"        
                action [
                    Function(doll.set_current_category, v.key),
                    SelectedIf(doll._current_category_key == v.key)
                ]
                at hover_effect_category
                style "cbuttons_button" 

style cbuttons_hbox:
    spacing dressup.cbuttons.spacing
    align dressup.cbuttons.align
 
style cbuttons_button_text:
    size dressup.cbuttons.text_size
    color gui.text_color
    hover_color gui.selected_color
    align dressup.cbuttons.text_align

style cbuttons_button:
    background "gui_bg"
    xsize dressup.cbuttons.button_width
    ysize dressup.cbuttons.button_height

## Group Buttons ############################################################
##
## Displays overarching groups of item categories

screen group_buttons():
    style_prefix "gbuttons"
    hbox:       
        for k in catalogue.group_keys:
            button: 
                text k.capitalize() style "gbuttons_button_text"
                action [
                    Function(doll.set_current_group, k),
                    SelectedIf(doll.current_group_key == k)
                ]
                at hover_effect_groups
                style "gbuttons_button" 
                if  doll.current_group_key == k:
                    add Solid("#ffffff"):
                        xysize(dressup.gbuttons.button_width - 7, 10)
                        xoffset -4
                        yoffset 35

style gbuttons_hbox:
    spacing dressup.gbuttons.spacing
    align dressup.gbuttons.align
 
style gbuttons_button_text:
    align dressup.gbuttons.text_align
    size dressup.gbuttons.text_size
    color gui.text_color
    hover_color gui.selected_color

style gbuttons_button:
    xsize dressup.gbuttons.button_width
    ysize dressup.gbuttons.button_height
    background "gui_bg"

## Top Menu ####################################################################
##
## Displays global outfit creator actions.
##
## Available actions:
## Random - Generates a random outfit.
## Reset - Clears all current selections.
## Options - Opens the preferences menu.
## Save - Saves the current doll configuration.
## Menu - Returns to the main menu.
##
## This menu remains visible regardless of the currently selected category.

screen top_menu:
    style_prefix "top_menu"
    hbox:      
        textbutton "Random" action Function(doll.random_outfit)
        textbutton "Reset" action Function(doll.reset_all_selections)
        textbutton "Options" action ShowMenu("preferences")
        textbutton "Save" action Function(doll.save_doll)
        textbutton "Menu" action MainMenu()

style top_menu_button is gui_button
style top_menu_button_text is gui_button_text

style top_menu_hbox:
    spacing 30
    align(.5, .5)

style top_menu_button_text:
    size gui.notify_text_size
    color gui.idle_small_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    align(.5, .5)

################################################################################
# Root Screens
################################################################################

## Doll Panel ##################################################################

screen doll_panel():
    add doll.get_doll(dynamic=picker)

## Control Panel ###############################################################

screen control_panel():
    vbox spacing 15 yoffset 15:  
        use top_menu()
        vbox spacing -2:  
            order_reverse True                  
            use group_buttons()
            frame:
                background "category_bg"
                padding(
                    dressup.control_panel.padding,
                    dressup.control_panel.padding,
                    dressup.control_panel.padding,
                    dressup.control_panel.padding
                )
                xsize dressup.grid.width + dressup.control_panel.padding * 2
                vbox:
                    spacing 10
                    use category_buttons()              
                    use item_grid()
        use color_menu()                      

## Outfits UI ##################################################################
##
## Main dress-up interface.
##
## This screen assembles all components required for outfit creation and
## customization. The doll preview updates automatically in response to item
## and color selection changes.

screen outfits_ui():
    add "dressup_background"
    hbox spacing (config.screen_width - DOLL_DATA.width - dressup.grid.width)//3 :   
        use doll_panel()
        use control_panel()

                

        
            

