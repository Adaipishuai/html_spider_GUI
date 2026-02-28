import re
from lxml import etree

def match_urls(content, pattern):
    return re.findall(pattern, content)

def match_xpaths(url,html_content, xpaths):
    tree = etree.HTML(html_content)
    extracted_data = {'url': url}

    for key, xpath in xpaths.items():
        try:
            extracted_data[key] = tree.xpath(xpath)
        except Exception as e:
            print(f"Error extracting {key} with XPath '{xpath}': {e}")
            extracted_data[key] = None  
    return extracted_data
