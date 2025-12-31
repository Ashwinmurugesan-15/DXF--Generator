# Import beam validator from the library
from beam_lib.beam_validator import BeamValidator

# Import custom validation exception
from beam_lib.exceptions import BeamValidationError


def main():
    # CLI entry point for beam validation
    print("--- Beam Validator CLI ---")

    # Read beam length from user
    try:
        length = float(input("Enter Beam Length (mm): "))
    except ValueError:
        print(" Invalid input: Length must be a number.")
        return

    # Read beam width from user
    try:
        width = float(input("Enter Beam Width (mm): "))
    except ValueError:
        print(" Invalid input: Width must be a number.")
        return

    # Read beam depth from user
    try:
        depth = float(input("Enter Beam Depth (mm): "))
    except ValueError:
        print(" Invalid input: Depth must be a number.")
        return

    # Collect user inputs into a dictionary
    beam_input = {
        "length": length,
        "width": width,
        "depth": depth
    }

    # Call library validator and handle validation result
    try:
        BeamValidator.validate(beam_input)
        print(" Beam validation passed. Input is valid.")
    except BeamValidationError as err:
        print(" Beam validation failed:")
        print(err)


# Run CLI only when executed directly
if __name__ == "__main__":
    main()
