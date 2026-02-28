import aiohttp, asyncio
from utils.utils_requests import *
from utils.utils_storage import *
from utils.utils_queue import AsyncQueueManager
from utils.utils_match import match_urls, match_xpaths
from utils.utils_url import *

async def bfs_scraping(start_url, sub_domin, source_pattern, xpaths, max_concurrent_requests, output_file,log_callback):
    """
    异步 BFS 爬虫
    """
    queue_manager = AsyncQueueManager()
    await queue_manager.add_to_todo(start_url)
    semaphore = asyncio.Semaphore(max_concurrent_requests)
    write_queue = asyncio.Queue()
    writer_task = asyncio.create_task(data_writer(write_queue, output_file))
    async with aiohttp.ClientSession() as session:
        while not queue_manager.is_todo_empty():
            url = await queue_manager.get_from_todo()
            if not url or url in queue_manager.completed_set:
                continue

            log_callback(f"正在爬取: {url}")
            page_content = await get_page_content(session, url, semaphore, log_callback)
            if not page_content:
                continue

            # 提取页面中的所有 URL
            urls_in_page = GetUrlsFromPage(page_content)

            for raw_url in urls_in_page:
                absolute_url = GetAbsoluteUrl(url, raw_url)
                if not absolute_url:
                    continue

                if match_urls(absolute_url, sub_domin or url):
                    await queue_manager.add_to_todo(absolute_url)

            # 提取页面数据并保存
            if match_urls(url, source_pattern):
                data = match_xpaths(url, page_content, xpaths)
                log_callback(f"提取数据: {data}")
                await write_queue.put(str(data))

            # 将 URL 标记为已爬取
            await queue_manager.mark_completed(url)
    await write_queue.put(None)  # 发送结束标志
    await writer_task
    log_callback(f"爬取完成！总共爬取了 {queue_manager.get_completed_count()} 个 URL。")

async def start_scraping(start_url, sub_domin, source_pattern, xpaths, max_concurrent_requests, output_file,log_callback):
    """
    启动异步爬虫
    """
    await bfs_scraping(start_url, sub_domin, source_pattern, xpaths, max_concurrent_requests, output_file,log_callback)
