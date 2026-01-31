# Objective
This project aims to help understand the differences between requests and httpx by comparing their APIs, use cases, and performance, with an emphasis on synchronous vs asynchronous request handling.

# Requests
[Requests](https://docs.python-requests.org/en/latest/index.html) is a widely adopted, beginner-friendly Python library for sending HTTP requests. It provides a simple, <b>synchronous</b> API that makes interacting with REST APIs easy and readable, which is why it remains a go-to choice for many Python developers.

# HTTPX
[HTTPX](https://www.python-httpx.org/) is a modern HTTP client for Python that was designed with modern Python applications in mind. Its API will feel familiar to anyone who has used Requests, which makes it easy to learn and adopt.

One of the main differences is that HTTPX supports both traditional synchronous requests and asynchronous requests using `async` / `await`. This makes it a good option in scenarios where you need to make many requests at the same time, while still being perfectly usable for simple, one-off HTTP calls. Like Requests, it aims to be readable and straightforward, but offers additional flexibility for different application needs.
