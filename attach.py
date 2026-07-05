import json
import allure
from allure_commons.types import AttachmentType
from requests import Response


def add_screenshot(driver):
    png = driver.get_screenshot_as_png()
    allure.attach(body=png, name='screenshot', attachment_type=AttachmentType.PNG, extension='.png')


def add_console_logs(driver):
    log = "".join(f'{text}\n' for text in driver.execute("getLog", {'type': 'browser'})['value'])
    allure.attach(log, 'browser_logs', AttachmentType.TEXT, '.log')


def add_page_source(driver):
    html = driver.page_source
    allure.attach(html, 'page_source', AttachmentType.HTML, '.html')


def add_video(driver):
    video_url = "https://selenoid.autotests.cloud/video/" + driver.session_id + ".mp4"
    html = "<html><body><video width='100%' height='100%' controls autoplay><source src='" \
           + video_url \
           + "' type='video/mp4'></video></body></html>"
    allure.attach(html, 'video_' + driver.session_id, AttachmentType.HTML, '.html')


def add_api_request(method: str, url: str, params=None, body=None):
    request_data = {"method": method,
                    "url": url,
                    "params": params,
                    "body": body
                    }

    allure.attach(
        body=json.dumps(
            request_data,
            ensure_ascii=False,
            indent=2,
            default=str,
        ),
        name="API request",
        attachment_type=AttachmentType.JSON,
    )


def add_api_response(response: Response):
    try:
        body = response.json()
    except ValueError:
        body = response.text

    response_data = {
        "status_code": response.status_code,
        "headers": dict(response.headers),
        "body": body
    }

    allure.attach(
        body=json.dumps(
            response_data,
            ensure_ascii=False,
            indent=2,
            default=str,
        ),
        name="API response",
        attachment_type=AttachmentType.JSON
    )
