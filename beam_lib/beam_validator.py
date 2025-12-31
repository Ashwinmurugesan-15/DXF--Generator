# Custom exception raised when beam validation fails
from .exceptions import BeamValidationError

# Engineering maximum limits for beam dimensions (in mm)
from config.engineering_limits import MAX_BEAM_LENGTH_MM, MAX_BEAM_WIDTH_MM, MAX_BEAM_DEPTH_MM


class BeamValidator:
    # Minimum allowed value for beam dimensions
    MIN_VALUE = 1

    # Maximum allowed values per beam parameter
    LIMITS = {
        "length": MAX_BEAM_LENGTH_MM,
        "width": MAX_BEAM_WIDTH_MM,
        "depth": MAX_BEAM_DEPTH_MM
    }

    @classmethod
    def validate(cls, beam_data: dict):
        # Entry point: validates schema and geometry
        cls._validate_schema(beam_data)
        cls._validate_geometry(beam_data)

    @staticmethod
    def _validate_schema(beam_data: dict):
        # Checks required fields and data types
        required_fields = ["length", "width", "depth"]

        for field in required_fields:
            if field not in beam_data:
                raise BeamValidationError(
                    f"Missing required field: {field}"
                )

            if not isinstance(beam_data[field], (int, float)):
                raise BeamValidationError(
                    f"{field} must be a number"
                )

    @classmethod
    def _validate_geometry(cls, beam_data: dict):
        # Ensures values are within engineering limits
        for name, value in beam_data.items():
            max_limit = cls.LIMITS.get(name)

            if max_limit is not None:
                if not (cls.MIN_VALUE <= value <= max_limit):
                    raise BeamValidationError(
                        f"{name}={value} must be between "
                        f"{cls.MIN_VALUE} and {max_limit}"
                    )
