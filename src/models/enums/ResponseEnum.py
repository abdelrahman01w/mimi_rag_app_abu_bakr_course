from enum import Enum

class ResponseSignal(Enum):
    FILE_VALIDATE_SUCCESS = "file_validate_success"
    FILE_TYPE_NOT_SUPPORTED = "file_type_not_supported"
    FILE_SIZE_EXCEEDED = "file_size_exceeded"
    FILE_UPLOADED_SECCESS = "file_upload_success"
    FILE_UPLOADED_FAILED = "file_upload_failed"
    PROCESSING_FAILED = "processing_failed"
    PROCESSING_SUCCESS = "processing_success"

    