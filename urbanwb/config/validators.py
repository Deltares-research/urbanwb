def validate_base_ranges(nonnegative_values, fractions):
    negative_values = [value for value in nonnegative_values if value < 0]
    invalid_fractions = [value for value in fractions if value > 1 or value < 0]
    if negative_values:
        print(negative_values)
        raise ValueError("Error: Parameter is negative.")
    if invalid_fractions:
        print(invalid_fractions)
        raise ValueError("Error: Fraction is over 1 or negative.")


def validate_measure_area(total_area, component_areas):
    if total_area != sum(component_areas):
        raise ValueError("Error: Measure area info error")


def validate_measure_options(button_values, num_stor_lvl, runoff_to_stor_layer):
    invalid_buttons = [value for value in button_values if value != 0 and value != 1]
    if invalid_buttons:
        print(invalid_buttons)
        raise ValueError("Error: Button Parameter can only be 0 or 1.")
    if num_stor_lvl != 1 and num_stor_lvl != 2 and num_stor_lvl != 3:
        raise ValueError(
            "Error: Number of storage levels can only be (1, 2 or 3) (integer)"
        )
    if runoff_to_stor_layer != 1 and runoff_to_stor_layer != 3:
        raise ValueError(
            "Error: runoff_to_stor_layer (Runoff from other areas into storage layer) can only be (1 or 3)"
        )
