import os


def response(path, message=None):
    if message is None:
        message = os.environ.get("SERVER_MESSAGE", "Hello, production!")
    if path == "/":
        return "200 OK", message + "\n"
    if path == "/error":
        return "500 Internal Server Error", "controlled error\n"
    return "404 Not Found", "not found\n"


def app(environ, start_response):
    status, body = response(environ.get("PATH_INFO", "/"))
    start_response(status, [("Content-Type", "text/plain; charset=utf-8")])
    return [body.encode("utf-8")]
