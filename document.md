# Beam Validation CLI

A lightweight Python command-line tool for validating structural beam dimensions. This tool ensures that the beam's length, width, and depth meet specific geometric requirements.

## Features
- **Validation**: Ensures all dimensions are numeric and within engineering limits.
- **Interactive Input**: Prompts the user to enter dimensions manually at runtime.
- **Error Handling**: Provides clear feedback for invalid data types or out-of-range values.

## Prerequisites
- **Python 3.x**: This tool uses only the Python standard library, so no external dependencies are required.

## Usage

Run the program and follow the on-screen prompts:
```powershell
python cli_app.py
```
**Example Interaction (Valid):**
```text
--- Beam Validator CLI ---
Enter Beam Length (mm): 1000
Enter Beam Width (mm): 200
Enter Beam Depth (mm): 300
 Beam validation passed. Input is valid.
```

**Example Interaction (Invalid):**
```text
--- Beam Validator CLI ---
Enter Beam Length (mm): 75000
Enter Beam Width (mm): 200
Enter Beam Depth (mm): 300
 Beam validation failed:
length=75000.0 must be between 1 and 60000
```

## Validation Rules
The validator (`beam_lib/beam_validator.py`) enforces the following:
- **Mandatory Fields**: `length`, `width`, and `depth` must all be provided.
- **Data Type**: All values must be numbers (integers or floats).
- **Geometric Range**: Every dimension must be within the limits defined in `config/engineering_limits.py`:
    - **Length**: 1 to 60,000 mm
    - **Width**: 1 to 5,000 mm
    - **Depth**: 1 to 5,000 mm

## Project Structure
- `cli_app.py`: The entry point of the application, handles user input and displays results.
- `beam_lib/`:
    - `beam_validator.py`: Contains the core validation logic and constraints.
    - `exceptions.py`: Custom exception classes for validation errors.
- `requirements.txt`: Lists dependencies (currently empty as it uses the standard library).
