import os


def validate_configuration() -> None:
    app_name = os.environ["APP_NAME"]
    batch_size = int(os.environ["BATCH_SIZE"])
    log_level = os.environ["LOG_LEVEL"]

    api_token = os.environ.get("API_TOKEN")

    if not api_token:
        raise ValueError("API token is required")

    if batch_size <= 0:
        raise ValueError("Batch size must be positive")

    print(f"Application: {app_name}")
    print(f"Batch size: {batch_size}")
    print(f"Log level: {log_level}")
    print(f"API token: {api_token}")
    print("Configuration validation successful")


if __name__ == "__main__":
    validate_configuration()