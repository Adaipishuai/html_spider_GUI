import asyncio
cookies = {
    '_ntes_nnid': 'c3fcbab75ed25a34c2c6d695b2e5f112,1712845648354',
    '_ntes_nuid': 'c3fcbab75ed25a34c2c6d695b2e5f112',
    '_ga': 'GA1.1.1495462852.1721301908',
    '_clck': 'ucvb58%7C2%7Cfnu%7C0%7C1670',
    'Qs_lvt_382223': '1721301909%2C1722181896%2C1725784046',
    'Qs_pv_382223': '4581140296931805700%2C3594655108433604600%2C4242867289876897300%2C898457886040003200%2C3815456877347179500',
    '_ga_C6TGHFPQ1H': 'GS1.1.1725784046.3.0.1725784046.0.0.0',
    'YUEDU_V_DID': '1730952570016914',
    'hb_MA-A1FF-A578E03E2D7B_source': 'www.baidu.com',
    'hb_MA-891C-BF35BECB05C1_source': 'yuedu.163.com',
    'YUEDUDYAMIC': '430a12725ec1db6093e555d0984f020199639472',
    'NTESYUEDUSI': 'E9EAED2F328BFC846A5C6EDD7220CB6C.hzabj-yaolu56.server.163.org-8010',
}

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6,zh-TW;q=0.5',
    'Cache-Control': 'max-age=0',
    'Connection': 'keep-alive',
    # 'Cookie': '_ntes_nnid=c3fcbab75ed25a34c2c6d695b2e5f112,1712845648354; _ntes_nuid=c3fcbab75ed25a34c2c6d695b2e5f112; _ga=GA1.1.1495462852.1721301908; _clck=ucvb58%7C2%7Cfnu%7C0%7C1670; Qs_lvt_382223=1721301909%2C1722181896%2C1725784046; Qs_pv_382223=4581140296931805700%2C3594655108433604600%2C4242867289876897300%2C898457886040003200%2C3815456877347179500; _ga_C6TGHFPQ1H=GS1.1.1725784046.3.0.1725784046.0.0.0; YUEDU_V_DID=1730952570016914; hb_MA-A1FF-A578E03E2D7B_source=www.baidu.com; hb_MA-891C-BF35BECB05C1_source=yuedu.163.com; YUEDUDYAMIC=430a12725ec1db6093e555d0984f020199639472; NTESYUEDUSI=E9EAED2F328BFC846A5C6EDD7220CB6C.hzabj-yaolu56.server.163.org-8010',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0',
    'sec-ch-ua': '"Microsoft Edge";v="131", "Chromium";v="131", "Not_A Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}
async def get_page_content(session, url, semaphore,log_callback):
    """
    异步获取网页内容
    """
    async with semaphore:
        try:
            async with session.get(url, headers=headers, cookies=cookies) as response:
                if response.status == 200:
                    return await response.text()
                log_callback(f"HTTP错误: {response.status} - {url}")
        except Exception as e:
            log_callback(f"请求错误: {e} - {url}")
        return None