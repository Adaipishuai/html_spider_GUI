import json
import asyncio
from bfs_scraper import start_scraping
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from threading import Thread

def load_config_from_file(file_path):
    """
    从 JSON 文件中加载配置。
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception as e:
        messagebox.showerror("错误", f"加载配置文件失败: {e}")
        return None

def run_crawler(start_url, sub_domin, source_pattern, xpaths, max_concurrent_requests, output_file, log_callback):
    """
    运行爬虫，封装成同步接口，供 GUI 调用。
    """
    asyncio.run(
        start_scraping(
            start_url=start_url,
            sub_domin=sub_domin,
            source_pattern=source_pattern,
            xpaths=xpaths,
            max_concurrent_requests=max_concurrent_requests,
            output_file=output_file,
            log_callback=log_callback,
        )
    )

def log_to_gui(message):
    """
    将日志写入到文本框。
    """
    text_log.insert(tk.END, f"{message}\n")
    text_log.see(tk.END)


def start_crawling():
    """
    启动爬虫
    """
    if not loaded_config:
        messagebox.showerror("错误", "请先加载配置文件！")
        return

    # 获取配置文件中的参数
    start_url = loaded_config.get("start_url", "")
    sub_domin = loaded_config.get("sub_domain", "")
    source_pattern = loaded_config.get("source_pattern", "")
    xpaths = loaded_config.get("xpaths", {})

    max_concurrent_requests = int(spinbox_max_requests.get())
    output_file = entry_output_file.get()

    if not start_url or not sub_domin or not source_pattern or not output_file:
        messagebox.showerror("错误", "配置文件或必要字段缺失！")
        return

    def run_task():
        try:
            run_crawler(
                start_url,
                sub_domin,
                source_pattern,
                xpaths,
                max_concurrent_requests,
                output_file,
                log_callback=log_to_gui,
            )
            messagebox.showinfo("完成", "爬虫任务已完成！")
        except Exception as e:
            log_to_gui(f"错误: {e}")
            messagebox.showerror("错误", f"爬虫运行时出错：{e}")

    thread = Thread(target=run_task)
    thread.daemon = True  # 守护线程，防止程序无法退出
    thread.start()


def choose_config_file():
    """
    打开文件选择对话框以加载 JSON 配置文件
    """
    global loaded_config
    file_path = filedialog.askopenfilename(
        filetypes=[("JSON 文件", "*.json"), ("所有文件", "*.*")]
    )
    if file_path:
        loaded_config = load_config_from_file(file_path)
        if loaded_config:
            label_config_file_path.config(text=f"已选择配置文件: {file_path}")


def choose_output_file():
    """
    打开文件选择对话框
    """
    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("csv 文件", "*.csv"), ("所有文件", "*.*")],
    )
    if file_path:
        entry_output_file.delete(0, tk.END)
        entry_output_file.insert(0, file_path)

root = tk.Tk()
root.title("静态页面爬虫工具")

loaded_config = None

frame = ttk.Frame(root, padding="10")
frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

ttk.Label(frame, text="加载配置文件:").grid(row=0, column=0, sticky=tk.W)
ttk.Button(frame, text="选择配置", command=choose_config_file).grid(row=0, column=1, sticky=tk.W)

label_config_file_path = ttk.Label(frame, text="未选择配置文件")
label_config_file_path.grid(row=1, column=1, sticky=tk.W)

ttk.Label(frame, text="并发请求数:").grid(row=2, column=0, sticky=tk.W)
spinbox_max_requests = ttk.Spinbox(frame, from_=1, to=50, width=5)
spinbox_max_requests.set(5)
spinbox_max_requests.grid(row=2, column=1, sticky=tk.W)

ttk.Label(frame, text="输出文件:").grid(row=3, column=0, sticky=tk.W)
entry_output_file = ttk.Entry(frame, width=50)
entry_output_file.grid(row=3, column=1, sticky=(tk.W, tk.E))
ttk.Button(frame, text="选择文件", command=choose_output_file).grid(row=3, column=2, sticky=tk.W)

ttk.Button(frame, text="开始爬取", command=start_crawling).grid(row=4, column=1, sticky=(tk.W, tk.E))

text_log = tk.Text(root, wrap=tk.WORD, height=15, width=80)
text_log.grid(row=5, column=0, padx=10, pady=10, sticky=(tk.W, tk.E, tk.N, tk.S))

for child in frame.winfo_children():
    child.grid_configure(padx=5, pady=5)

root.mainloop()
