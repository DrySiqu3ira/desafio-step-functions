def lambda_handler(event, context):
    payload = event.get('input', event)
    return {
        "status": "OK",
        "received": payload,
        "message": "Lambda executada com sucesso"
    }
