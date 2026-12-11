from src.reader import iterate_elements

from pydicom import Dataset

def test_nested_identifiers_are_found():
    medical_image = Dataset()

    medical_image.PatientName = ""

    nested_dataset = Dataset()

    nested_dataset.PatientName = "DOE^JANE"
    nested_dataset.PatientID = "SYNTH-001"

    medical_image.RequestAttributesSequence = [
        nested_dataset
    ]

    discovered_values = [
        str(element.value)
        for element in iterate_elements(medical_image)
        # Only include elements that are not sequences (SQ) to avoid nested datasets
        if element.VR != "SQ"
    ]

    assert "DOE^JANE" in discovered_values

    assert "SYNTH-001" in discovered_values


# Shortcut command for test.py: .\.venv\Scripts\python.exe -m pytest -q