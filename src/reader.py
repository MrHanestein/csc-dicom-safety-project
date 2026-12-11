import pydicom

# This module provides utility functions for reading DICOM files and iterating through their elements. It uses the pydicom library to handle DICOM files.
def read_dicom_file(path):
    return pydicom.dcmread(path)

def iterate_elements(medical_image):
    # If the medical image has file meta information, yield those elements first
    if hasattr(medical_image, "file_meta"):
        # Loop through all elements in the file meta information
        for elements in medical_image.file_meta:
            yield elements

    # Loop through all nested elements in the dataset
    for elements in medical_image.iterall():
        # Return the elements
        yield elements