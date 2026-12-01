def color_pick(color_name):
    color_preset = {
        'white': [255, 255, 255],
        'black': [0, 0, 0],
        'gray': [80, 80, 80],
        'success': [92, 184, 92],
        'danger': [217, 83, 79],
        'primary': [2, 117, 216],
        'info': [91, 192, 222],
        'warning': [240, 173, 78],
        'brown': [163, 117, 84],
        'deep-warning': [218, 165, 32],
        'green' : [0, 184, 96]
    }
    result = color_preset.get(color_name)
    return result




