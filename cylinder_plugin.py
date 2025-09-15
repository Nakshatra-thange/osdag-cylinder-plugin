# File: cylinder_plugin.py

class Cylinder:
    """
    A concrete implementation of a shape plugin for a Cylinder.
    """

    @property
    def shape_name(self) -> str:
        return "Cylinder"

    def compute_properties(self, parameters: dict) -> dict:
        # For the demo, we can return dummy data.
        return {
            'volume': 785.4,
            'surface_area': 471.24
        }

    def generate_geometry(self, parameters: dict) -> dict:
        return {
            'type': 'cylinder',
            'radius': 5,
            'height': 10
        }

# This function is what our main app will look for to get the plugin class.
def get_plugin_class():
    return Cylinder
