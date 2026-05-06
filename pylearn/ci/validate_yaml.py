"""
Curriculum Integrity CI - YAML Schema Validation

This module implements strict validation for curriculum.yaml, lesson.yaml, and hints.yaml.
"""
import yaml
from pathlib import Path
from typing import Dict, Any, List


def validate_yaml_schema(path: Path, schema_type: str) -> List[str]:
    """Validate a YAML file against its expected schema."""
    errors = []
    
    if not path.exists():
        errors.append(f"{path}: File not found")
        return errors
    
    with open(path) as f:
        try:
            data = yaml.safe_load(f)
        except yaml.YAMLError as e:
            errors.append(f"{path}: YAML parse error - {e}")
            return errors
    
    if schema_type == "curriculum":
        errors.extend(_validate_curriculum_schema(path, data))
    elif schema_type == "lesson":
        errors.extend(_validate_lesson_schema(path, data))
    elif schema_type == "hints":
        errors.extend(_validate_hints_schema(path, data))
    
    return errors


def _validate_curriculum_schema(path: Path, data: Dict[str, Any]) -> List[str]:
    """Validate curriculum.yaml schema."""
    errors = []
    
    required_fields = ["version", "tracks", "lessons"]
    for field in required_fields:
        if field not in data:
            errors.append(f"{path}: Missing required field '{field}'")
    
    if "tracks" in data and not isinstance(data["tracks"], list):
        errors.append(f"{path}: 'tracks' must be a list")
    
    if "lessons" in data and not isinstance(data["lessons"], list):
        errors.append(f"{path}: 'lessons' must be a list")
    
    return errors


def _validate_lesson_schema(path: Path, data: Dict[str, Any]) -> List[str]:
    """Validate lesson.yaml schema."""
    errors = []
    
    required_fields = ["title", "description", "difficulty"]
    for field in required_fields:
        if field not in data:
            errors.append(f"{path}: Missing required field '{field}'")
    
    if "difficulty" in data:
        valid_levels = ["beginner", "intermediate", "advanced"]
        if data["difficulty"] not in valid_levels:
            errors.append(f"{path}: Invalid difficulty '{data['difficulty']}'. Must be one of {valid_levels}")
    
    return errors


def _validate_hints_schema(path: Path, data: Dict[str, Any]) -> List[str]:
    """Validate hints.yaml schema."""
    errors = []
    
    if not isinstance(data, dict):
        errors.append(f"{path}: hints.yaml must be a dictionary")
        return errors
    
    for level, hint in data.items():
        if not isinstance(hint, str):
            errors.append(f"{path}: Hint level '{level}' must be a string")
    
    return errors


def validate_all_curriculum_files(root: Path) -> Dict[str, List[str]]:
    """Validate all curriculum-related YAML files in the project."""
    results = {}
    
    # Check root curriculum.yaml
    curriculum_path = root / "curriculum.yaml"
    if curriculum_path.exists():
        results[str(curriculum_path)] = validate_yaml_schema(curriculum_path, "curriculum")
    
    # Check all lesson.yaml and hints.yaml files
    for lesson_dir in root.glob("lessons/**/"):
        lesson_yaml = lesson_dir / "lesson.yaml"
        hints_yaml = lesson_dir / "hints.yaml"
        
        if lesson_yaml.exists():
            results[str(lesson_yaml)] = validate_yaml_schema(lesson_yaml, "lesson")
        
        if hints_yaml.exists():
            results[str(hints_yaml)] = validate_yaml_schema(hints_yaml, "hints")
    
    return results


if __name__ == "__main__":
    import sys
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    results = validate_all_curriculum_files(root)
    
    has_errors = False
    for file_path, errors in results.items():
        if errors:
            has_errors = True
            print(f"\nErrors in {file_path}:")
            for error in errors:
                print(f"  - {error}")
    
    if not has_errors:
        print("All curriculum YAML files validated successfully!")
        sys.exit(0)
    else:
        print("\nValidation failed!")
        sys.exit(1)