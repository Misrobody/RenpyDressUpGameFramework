################################################################################
# Image definitions
################################################################################

image gui_bg = Frame("gui/frame.png", 10, 10) 

transform category_bg_color:
    matrixcolor TintMatrix(dressup.cbar.group_selected_color)

image category_bg:
    Frame("gui/frame.png", 10, 10)
    #Solid(dressup.cbar.group_selected_color)
    #category_bg_color

transform top_menu_color:
    matrixcolor TintMatrix("#ffffff")

image top_menu_bg:
    Frame("gui/frame.png", 10, 10)
    top_menu_color

image dressup_background = Solid("#dadada")


################################################################################
# Transform definitions
################################################################################

### Master transform

# Applies configurable color effects to interactive UI elements.
#
# Args:
#   color: Base tint applied to all states.
#   *_brightness: Brightness adjustment for each state.
#       0.0 = unchanged, negative = darker, positive = lighter.
#   *_saturation: Saturation multiplier for each state.
#       1.0 = unchanged, 0.0 = grayscale, >1.0 = more saturated.
#
# States:
#   idle: Default appearance.
#   hover: Mouse hovering over the element.
#   selected_idle: Selected, without hover.
#   selected_hover: Selected and hovered.

transform ui_color_effect(
    color="#FFFFFF",
    selected_color = "#ffd932",
    idle_brightness=0.0,
    hover_brightness=-0.08,
    selected_hover_brightness=0.08
):
    on idle:
        matrixcolor TintMatrix(color) * BrightnessMatrix(idle_brightness)

    on hover:
        matrixcolor TintMatrix(color) * BrightnessMatrix(hover_brightness)

    on selected_idle:
        matrixcolor TintMatrix(selected_color)

    on selected_hover:
        matrixcolor TintMatrix(selected_color) * BrightnessMatrix(selected_hover_brightness)

### Derived transforms

define dressup.clothe_color = "#00000000"
transform hover_effect_clothes:
    ui_color_effect(dressup.clothe_color)

transform hover_effect_category:
    ui_color_effect(
        dressup.cbar.category_color,
        selected_color = dressup.cbar.category_selected_color,
    )

transform hover_effect_groups:
    ui_color_effect(
        dressup.cbar.group_color,
        selected_color = dressup.cbar.group_selected_color
    )

define dressup.swatch_color = "#00000000"
transform hover_effect_color:
    ui_color_effect(dressup.swatch_color)

define dressup.main_menu_button_color = "#00000000"
transform hover_effect_main:
    ui_color_effect(dressup.main_menu_button_color)