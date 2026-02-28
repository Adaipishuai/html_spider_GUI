from urllib.parse import urljoin
from bs4 import BeautifulSoup

def GetAbsoluteUrl(root_url, url):
    """
    将相对 URL 转换为绝对 URL。
    :param root_url: 页面根 URL。
    :param url: 要转换的相对 URL。
    :return: 绝对 URL 或空字符串。
    """
    if url.startswith("#") or url.startswith("javascript:"):
        return ""
    return urljoin(root_url, url)

def GetUrlsFromPage(page_content):
    """
    从 HTML 页面中提取所有唯一的 URL。
    :param page_content: HTML 页面内容。
    :return: 提取的 URL 集合。
    """
    soup = BeautifulSoup(page_content, 'html.parser')
    return set(a_tag.get('href') for a_tag in soup.find_all('a') if a_tag.get('href'))
