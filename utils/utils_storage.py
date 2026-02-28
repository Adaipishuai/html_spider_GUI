import threading, json,csv,asyncio


async def data_writer(write_queue, output_file):
    """
    异步写入协程
    """
    with open(output_file, "a", encoding="utf-8") as f:
        while True:
            data = await write_queue.get()
            if data is None:  # 写入任务结束的标志
                break
            f.write(data + "\n")
            write_queue.task_done()