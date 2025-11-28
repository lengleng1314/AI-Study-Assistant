import os
import chromadb
from chromadb.utils import embedding_functions

# ================= 配置 =================
# 数据文件夹的名字
DATA_FOLDER = "C:/Users/Admin/PycharmProjects/PythonProject/AI_learn/data"
# 数据库存放的名字
DB_PATH = "./my_vector_db_2"


def main():
    print("Step 1: 正在初始化嵌入模型 (第一次运行会下载模型，请耐心等待)...")
    # 使用本地免费模型，把文字变成向量
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="C:/Users/Admin/PycharmProjects/PythonProject/AI_learn/my_model_cn")

    print("Step 2: 正在扫描文件...")
    documents = []
    metadatas = []
    ids = []

    if not os.path.exists(DATA_FOLDER):
        print(f"❌ 错误：找不到 {DATA_FOLDER} 文件夹！")
        return

    # 遍历文件夹
    files = os.listdir(DATA_FOLDER)
    for idx, filename in enumerate(files):
        if filename.endswith(".md"):
            file_path = os.path.join(DATA_FOLDER, filename)
            # 读取内容
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()

            if content.strip():
                documents.append(content)
                metadatas.append({"source": filename})
                ids.append(str(idx))

    if not documents:
        print("❌ 没读到任何 md 文件，请检查 data 文件夹。")
        return

    print(f"Step 3: 读到了 {len(documents)} 个文件，正在存入数据库...")

    # 连接数据库 (会自动创建文件夹)
    client = chromadb.PersistentClient(path=DB_PATH)
    # 创建集合 (如果有旧的，先删掉重建，保证数据最新)
    try:
        client.delete_collection("exam_collection")
    except:
        pass

    collection = client.create_collection(name="exam_collection", embedding_function=ef)

    # 批量存入 (防止内存溢出，每50个存一次)
    batch_size = 50
    for i in range(0, len(documents), batch_size):
        end = min(i + batch_size, len(documents))
        collection.add(
            documents=documents[i:end],
            metadatas=metadatas[i:end],
            ids=ids[i:end]
        )
        print(f"  - 进度: {end}/{len(documents)}")

    print("🎉 成功！题库大脑构建完成！")


if __name__ == "__main__":
    main()