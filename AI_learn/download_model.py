

import os

# 1. 【关键】设置国内镜像站地址
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

from huggingface_hub import snapshot_download

print("🚀 开始从国内镜像下载模型，请耐心等待...")

# 2. 下载模型到当前目录下的 my_model 文件夹
model_path = snapshot_download(
    repo_id="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
    local_dir="my_model_cn",
    local_dir_use_symlinks=False  # 确保下载的是真实文件，不是快捷方式
)

print(f"✅ 模型下载成功！保存在: {model_path}")